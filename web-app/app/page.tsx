"use client"

import dynamic from "next/dynamic";
import { useEffect, useState } from "react";

const Map = dynamic(() => import("@/components/Map"), {
    ssr: false,
});

export default function Home() {
    const [antennes, setAntennes] = useState<Antenne[]>([]);

    return (
        <Map
            antennes={antennes}
            onBoundingChange={(corners) => {
                // corners: ICorners
                // Calculer min/max latitude et longitude
                const lats = [corners.nw.lat, corners.ne.lat, corners.sw.lat, corners.se.lat];
                const lons = [corners.nw.lng, corners.ne.lng, corners.sw.lng, corners.se.lng];

                const lat_min = Math.min(...lats)
                const lat_max = Math.max(...lats)
                const lon_min = Math.min(...lons)
                const lon_max = Math.max(...lons)
                console.log("oui")
                 fetch(`http://127.0.0.1:5000?lat_min=${lat_min}&lat_max=${lat_max}&lon_min=${lon_min}&lon_max=${lon_max}`)
                   .then(res => res.json())
                     .then(json => setAntennes(json));
            }}
        />
    );
}