import L from "leaflet";
import {useMap, useMapEvents} from "react-leaflet";
import {useEffect} from "react";

export interface ICorners {
    nw: L.LatLng
    ne: L.LatLng
    sw: L.LatLng
    se: L.LatLng
}

interface IMapCornersProps {
    onBoundingChange: (corners: ICorners) => void
}

export default function MapCorners({onBoundingChange}: IMapCornersProps) {
    const map = useMap();

    useEffect(() => {
        const bounds = map.getBounds();

        const ne = bounds.getNorthEast();
        const sw = bounds.getSouthWest();

        const corners = {
            nw: L.latLng(ne.lat, sw.lng),
            ne: ne,
            sw: sw,
            se: L.latLng(sw.lat, ne.lng),
        };

        onBoundingChange(corners);
    }, [map, onBoundingChange]);

    useMapEvents({
        moveend(e) {
            const map = e.target;
            const bounds = map.getBounds();

            const ne = bounds.getNorthEast();
            const sw = bounds.getSouthWest();

            const corners = {
                nw: L.latLng(ne.lat, sw.lng),
                ne,
                sw,
                se: L.latLng(sw.lat, ne.lng),
            };
            onBoundingChange(corners);
        },
    });

    return null;
}