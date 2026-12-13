document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll('img[src$=".svg"]').forEach((img) => {
    const parentLink = img.closest("a");
    if (parentLink) {
      parentLink.replaceWith(img);
    }

    const wrapper = document.createElement("div");
    wrapper.style.width = "600px";
    wrapper.style.height = "600px";
    wrapper.style.overflow = "hidden";
    wrapper.style.border = "1px solid #e0e0e0";
    wrapper.style.cursor = "grab";
    wrapper.style.position = "relative";

    // Let Panzoom control transform cleanly without flex-centering conflicts
    img.style.width = "100%";
    img.style.height = "100%";
    img.style.objectFit = "contain";
    img.style.display = "block";
    img.draggable = false;

    img.parentNode.insertBefore(wrapper, img);
    wrapper.appendChild(img);

    img.addEventListener("dragstart", (e) => e.preventDefault());

    const panzoom = Panzoom(img, {
      maxScale: 8,
      minScale: 0.5
    });

    wrapper.addEventListener("wheel", (e) => {
      e.preventDefault();
      panzoom.zoomWithWheel(e);
    }, { passive: false });
  });
});