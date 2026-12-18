---
title: Tutorial - Festive SVG Import
date: 2026-12-18
draft: false
author: concretedog
category: tutorial
cover:
  image: 3d_laser_tree.webp
---

Often, when laser cutting, for simple items we might bypass FreeCAD and choose another excellent open source tool such as [Inkscape](https://inkscape.org/). As a case in point we recently laid out and cut this simple tree decoration from such an SVG.

We decided we wanted a 3D printed version of the design and it makes a good example looking at simple FreeCAD approaches for working with SVG's. Before importing to FreeCAD we adjusted our SVG design making a pair of paths to form a line around the design which we planned to extrude and print in a different colour. We then resaved the SVG as the default Inkscape SVG file type. 

![Our Inkscape project file, a screenshot showing a festive tree pierced with small stars.](wider_outer.webp)

To begin we started with an empty project and worked on the Part workbench. There are many ways and workflows to achieve our results so know that the following approach is just one of many, however, it's a simple one that gets quick results. To import the SVG we simply used "file > import" and navigated to our SVG file. A dialogue asks to chose between opening the import as "Image formats (FreeCAD)" or as "SVG as Geometry (ImportSVG)". Chose "SVG as Geometry (ImportSVG)" and left click on "open".  

![A screenshot of FreeCAD, you can see the paths of the SVG imported and diplayed in the preview window as well as a list of the paths in the Model tree view.](import_svg_as_geometry.webp)

You should now see your SVG appear in the preview window and in the model tree see the collection of separate paths that the SVG contains as a list. Using the list we can find the outermost path of our festive tree design and select it. Next we can click the "Extrude" tool, and set the extrude to be reversed, and create a 2mm extrusion of the entire tree shape. Reversing the extrusion, in our case, meant that the extrusion was created under the imported paths and they remained on top of our design. 

![Screenshot of the preview area, the festive tree shape has been extruded underneath the imported paths.](first_extrude.webp)

We then repeated the extrusion process using each star shape path and the small circle path that makes a hanging hole for the final decoration. We can then, in turn select the internal extrusion items and the whole tree extrusion items and perform a "Boolean Cut" to cut the stars and circle shape out of our tree. 

![Screenshot of the preview area. The tree shape is beginning to have the internal star shapes cut out as holes through the item using the Boolean Cut tool.](performing_boolean_cuts.webp)

Once we completed the cut operations we then used the innermost outline path to make another small extrusion of 0.4mm depth. We then again performed a boolean cut to remove this from the upper surface of our design and this leaves a nice raised edge around our design we can 3D print in a different colour filament. 

![Screenshot of FreeCAD preview area with our final design. A festive tree shape with pierced stars, an outer borderline and a small circular hanging hole at the top.](final.webp)

With our design now complete we can use "File > Export" to export the design as an STL or a 3mf ready to be sliced for 3D printing. Most slicer software will allow you to add a filament swap process at a certain layer so we set our print file up to change the filament, to change the colour, to make the outer borderline a nice contrast. It's a simple design, but works well. 

![Screenshot of our design in a slicer program. The sliced design changes colour for the outer border layers indicating a filament change.](slicing.webp)

We hope you found this tutorial interesting and useful, and wherever you are, and what ever you may celebrate, we'd like to wish everyone a peaceful and happy festive season and best wished for 2027.
