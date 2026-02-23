"use client";

import {MapContainer, Marker, TileLayer} from "react-leaflet";
import MapCorners, {ICorners} from "@/components/MapCorners";
import L from "leaflet";
import iconUrl from "leaflet/dist/images/marker-icon.png";
import iconRetinaUrl from "leaflet/dist/images/marker-icon-2x.png";
import shadowUrl from "leaflet/dist/images/marker-shadow.png";
import MarkerClusterGroup from "react-leaflet-cluster";

export const DefaultIcon = L.icon({
    iconUrl,
    iconRetinaUrl,
    shadowUrl,
    iconSize: [25, 41],
    iconAnchor: [12, 41],
    popupAnchor: [1, -34],
    tooltipAnchor: [16, -28],
    shadowSize: [41, 41],
});

interface IMapProps {
    antennes: Antenne[]
    onBoundingChange: (corners: ICorners) => void
}

const createClusterCustomIcon = function (cluster) {
    return L.divIcon({
        html: `<span>${cluster.getChildCount()}</span>`,
        className: 'marker-cluster-custom',
        iconSize: L.point(40, 40, true),
    });
}

export default function Map({onBoundingChange, antennes}: IMapProps) {
    return (
        <MapContainer
            center={[43.62505, 3.862038]}
            zoom={13}
            className="w-screen h-screen"
        >
            <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"/>
            <MarkerClusterGroup iconCreateFunction={createClusterCustomIcon}>
                {antennes.map((antenne, i) => (
                    <Marker key={i} position={[antenne.latitude, antenne.longitude]} icon={DefaultIcon}/>
                ))}
            </MarkerClusterGroup>


            <MapCorners onBoundingChange={onBoundingChange}/>
        </MapContainer>
    );
}