let imagePlaceholder = document.getElementById("imagePlaceholder");

function showFile(input) {
  imagePlaceholder.innerHTML = "";
  if (input.files && input.files.length > 0) {
    const files = Array.from(input.files).sort((a, b) =>
      a.name.localeCompare(b.name, undefined, { numeric: true })
    );
    console.log(files.map(f => f.name));

    const results = new Array(files.length);
    let loaded = 0;

    files.forEach((file, index) => {
      const fileReader = new FileReader();
      fileReader.onload = function (event) {
        results[index] = { href: event.target.result, name: file.name };
        loaded++;
        if (loaded === files.length) {
          results.forEach(({ href, name }) => {
            const a = document.createElement("a");
            a.href = href;
            a.download = name;
            a.innerHTML = `<img src="${href}" alt="Image">`;
            a.addEventListener("click", e => e.preventDefault());
            imagePlaceholder.appendChild(a);
          });
        }
      };
      fileReader.readAsDataURL(file);
    });
  }
}