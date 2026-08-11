(function () {
  var slider = document.querySelector(".hero-slider");
  if (!slider) return;

  var slides = slider.querySelector(".slides");
  var dots = slider.querySelectorAll(".slider-dots button");
  var total = dots.length;
  var current = 0;
  var interval;

  function goTo(index) {
    current = (index + total) % total;
    slides.style.transform = "translateX(-" + current * 100 + "%)";
    dots.forEach(function (dot, i) {
      dot.classList.toggle("active", i === current);
    });
  }

  dots.forEach(function (dot, i) {
    dot.addEventListener("click", function () {
      goTo(i);
      resetAuto();
    });
  });

  function resetAuto() {
    clearInterval(interval);
    interval = setInterval(function () {
      goTo(current + 1);
    }, 5000);
  }

  goTo(0);
  resetAuto();
})();
