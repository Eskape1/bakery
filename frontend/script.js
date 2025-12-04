
const URL = "http://localhost:5000/cakes"

const list = document.querySelector("#products")

function toHTML(cake){
    /**
     * @typedef {Object} Cake
     * @property {number} id
     * @property {string} name
     * @property {number} price
     * @property {number} weight
     * @property {string} description
     */

    /**
     * @param {Cake} cake
     */

    return `    <a href="cake.html?id=${cake.id}" class="card">
                    <div class="thumb"><img src="images/${cake.id}.jpg" alt="${cake.name}"/></div>
                    <div class="meta">
                        <div>
                            <div class="title">${cake.name}</div>
                            <div class="desc">${cake.description} ${cake.weight}кг</div>
                        </div>
                        <div style="text-align:right">
                            <div class="price">${String(cake.price)} NOK</div>
                        </div>
                    </div>
                
                </a>`
}

function render(cakes = []){
    list.innerHTML = cakes.map(toHTML).join("")
}

async function start(){
    try {
        const response = await fetch(URL);
        const data = await response.json();
        render(data);
    } catch (err) {
        console.log(err);
        list.innerHTML = `<h1>Ошибка сервера</h1> <h3>${err}</h3>`;
    }
}

void start();