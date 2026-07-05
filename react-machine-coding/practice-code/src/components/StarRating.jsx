import React, {  useState } from "react";
import "../styles/star-rating.css";

/*
 * Star Rating — Logic Implementation Steps
 *
 * 1. Props
 *    - `rating` → total number of stars to render (e.g. rating={5} → 5 stars)
 *
 * 2. State
 *    - `starValue`  → persisted rating set on click (undefined until user clicks)
 *    - `hoverValue` → temporary preview while hovering (0 = not hovering)
 *
 * 3. Render stars
 *    - `new Array(rating).fill(0).map(...)` creates `rating` star elements
 *    - `index` is 0-based; use `index + 1` for 1-based star count
 *
 * 4. Gold / filled class logic (per star at `index`)
 *    - If hovering  → fill stars where `index < hoverValue`
 *    - If not hover → fill stars where `index < starValue`
 *    - Combined: `(hoverValue === 0 && index < starValue) || index < hoverValue`
 *
 * 5. Event handlers
 *    - onClick      → setStarValue(index + 1)   // save selected rating
 *    - onMouseEnter → setHoverValue(index + 1)  // preview fill on hover
 *    - onMouseLeave → setHoverValue(0)          // revert to saved rating
 *
 * 6. CSS
 *    - `.gold` class styles filled stars (see star-rating.css)
 */

function StarRating({ rating }) {

    const [starValue, setStarValue] = useState();
    const [hoverValue, setHoverValue] = useState(0);
    console.log(starValue)

  return (
    <>
      {new Array(rating).fill(0).map((value, index) => (
        <span key={index} className= {(hoverValue == 0 && index < starValue ) || index < hoverValue? "gold" : ""} onClick={()=>setStarValue(index+1)} onMouseEnter={()=>setHoverValue(index+1)} onMouseLeave={()=>setHoverValue(0)}>
          &#9733;
        </span>
      ))}
    </>
  );
}

export default StarRating;
