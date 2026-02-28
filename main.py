import pyvista as pv
import wizard

wizard.StartWizard()

# --- Dünya küresi ---
earth = pv.Sphere(radius=1.0, theta_resolution=64, phi_resolution=64)
earth = earth.texture_map_to_sphere(inplace=False)
earth_texture = pv.read_texture("earth_night.png")

# --- Mars küresi ---
mars = pv.Sphere(radius=0.6, center=(3, 0, 0), theta_resolution=64, phi_resolution=64)
mars = mars.texture_map_to_sphere(inplace=False)
mars_texture = pv.read_texture("moon.png")   # Mars texture dosyanı buraya koy

# --- Neptune küresi ---
neptune = pv.Sphere(radius=0.9, center=(6, 0, 0), theta_resolution=64, phi_resolution=64)
neptune = neptune.texture_map_to_sphere(inplace=False)
neptune_texture = pv.read_texture("neptune.png")   # Neptune texture dosyanı buraya koy

# --- Güneş küresi ---
sun = pv.Sphere(radius=2.0, center=(-8, 0, 0), theta_resolution=64, phi_resolution=64)
sun = sun.texture_map_to_sphere(inplace=False)
sun_texture = pv.read_texture("sun.png")   # Güneş texture dosyanı buraya koy

# --- Plotter ---
plotter = pv.Plotter()
plotter.set_background("black")

# Dünya ekle
plotter.add_mesh(earth, texture=earth_texture)

# Mars ekle
plotter.add_mesh(mars, texture=mars_texture)

# Neptune ekle
plotter.add_mesh(neptune, texture=neptune_texture)

# Güneş ekle
plotter.add_mesh(sun, texture=sun_texture, lighting=False)  # Güneş kendi ışığını yayar gibi görünür

# Işık ekle (Güneş'ten gelen ışık gibi)
light = pv.Light(position=(-8, 0, 0), focal_point=(0, 0, 0),
                 color='white', intensity=3.0)
plotter.add_light(light)

plotter.show()
