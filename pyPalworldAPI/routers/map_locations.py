"""Provide map location helpers."""

import os
from typing import Literal

from fastapi import APIRouter, Depends, Query, Security, status
from sqlmodel.ext.asyncio.session import AsyncSession

from pyPalworldAPI.models import models
from pyPalworldAPI.query import palapi as palapi_query
from pyPalworldAPI.utils.auth import get_current_active_user
from pyPalworldAPI.utils.customexception import APIError
from pyPalworldAPI.utils.custompage import Page
from pyPalworldAPI.utils.customresponses import PalworldAPIErrorResponses
from pyPalworldAPI.utils.database import get_session

router = APIRouter(
    tags=["Map Locations"],
    responses=PalworldAPIErrorResponses.responses_400_401_404,
    dependencies=(
        [Security(get_current_active_user, scopes=["APIUser:Read"])]
        if os.getenv("COMPOSE_PROFILES") == "USE_OAUTH2"
        else None
    ),
)


def _not_found() -> APIError:
    return APIError(
        status_code=status.HTTP_404_NOT_FOUND,
        content={
            "status": status.HTTP_404_NOT_FOUND,
            "message": "Nothing Found.",
        },
        headers=None,
    )


def _resource_category(resource: str | None) -> str | None:
    if not resource:
        return None
    return resource if resource.startswith("resource_") else f"resource_{resource}"


@router.get(
    "/map-locations/",
    response_model=Page[models.MapLocations],
    response_model_exclude_none=True,
    summary="Lookup Map Locations",
)
async def get_map_locations(
    category: str | None = Query(
        None,
        description="Filter locations by category.",
    ),
    map: Literal["world", "tree"] | None = Query(
        None,
        description="Filter locations to the world or tree map.",
    ),
    db: AsyncSession = Depends(get_session),
):
    """Lookup map location info."""
    item = await palapi_query.get_map_locations(db, category=category, map_name=map)
    if len(item.items) != 0:
        return item
    raise _not_found()


@router.get(
    "/resource-locations/",
    response_model=Page[models.MapLocations],
    response_model_exclude_none=True,
    summary="Lookup Resource Locations",
)
async def get_resource_locations(
    resource: str | None = Query(
        None,
        description=(
            "Filter by resource category. Accepts values such as "
            "`chromite` or `resource_chromite`."
        ),
    ),
    map: Literal["world", "tree"] | None = Query(
        None,
        description="Filter locations to the world or tree map.",
    ),
    db: AsyncSession = Depends(get_session),
):
    """Lookup resource map location info."""
    category = _resource_category(resource)
    item = await palapi_query.get_map_locations(
        db,
        category=category,
        map_name=map,
        category_prefix=None if category else "resource_",
    )
    if len(item.items) != 0:
        return item
    raise _not_found()


@router.get(
    "/map-location-categories/",
    response_model=list[str],
    response_model_exclude_none=True,
    summary="List Map Location Categories",
)
async def get_map_location_categories(
    resources_only: bool = Query(
        False,
        description="Only return resource categories.",
    ),
    db: AsyncSession = Depends(get_session),
):
    """List map location categories."""
    return await palapi_query.get_map_location_categories(
        db,
        category_prefix="resource_" if resources_only else None,
    )


@router.get(
    "/resource-locations/categories/",
    response_model=list[str],
    response_model_exclude_none=True,
    summary="List Resource Location Categories",
)
async def get_resource_location_categories(
    db: AsyncSession = Depends(get_session),
):
    """List resource map location categories."""
    return await palapi_query.get_map_location_categories(db, category_prefix="resource_")
