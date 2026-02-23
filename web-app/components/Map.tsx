"use client";

import {MapContainer, TileLayer} from "react-leaflet";
import MapCorners, {ICorners} from "@/components/MapCorners";

interface IMapProps {
    onBoundingChange: (corners: ICorners) => void
}

export default function Map({onBoundingChange}: IMapProps) {
    return (
        <MapContainer
            center={[48.8566, 2.3522]}
            zoom={13}
            className="w-screen h-screen"
        >
            <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
            <MapCorners onBoundingChange={onBoundingChange}/>
        </MapContainer>
    );
}