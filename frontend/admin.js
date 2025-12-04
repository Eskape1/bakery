const formHolder = document.getElementById('form-holder');
const buttons = document.querySelectorAll('.choice-button');
const result = document.getElementById("result")

buttons.forEach(button => {
    button.addEventListener('click',() => {
        buttons.forEach(b => {b.style.backgroundColor = '#b85a36';});
        result.innerHTML = ``
        button.style.backgroundColor = 'brown';

        if (button.id === 'make-button') {newForm()}
        else if (button.id === 'find-button') {findCake()}
    })
});

function newForm(cake = null, isPatch = false) {
    if (cake === null) {
        formHolder.innerHTML =  `
    <form method="post" class="form" id="form">
        <div>
            <label for="cake-name">Name</label>
            <input type="text" name="cake-name" id="cake-name" placeholder="cake_name" required>
            <label for="cake-weight">Weight in kg</label>
            <input type="number" name="cake-weight" id="cake-weight" placeholder="0.25" required>
            <label for="cake-description">Description</label>
            <input type="text" name="cake-description" id="cake-description" placeholder="Cake is beautiful" required>
            <label for="cake-price">Price</label>
            <input type="number" name="cake-price" id="cake-price" placeholder="99.99" required>

            <button id='new-change-cake' type="submit">SUBMIT</button>
        </div>
    </form>`
        document.getElementById("form").addEventListener("submit", async (e) => {
            e.preventDefault();
            await patchCake();
        });
    } else {
        formHolder.innerHTML =  `
    <form  method="post" class="form" id="form">
        <div>
            <label for="cake_name">Name</label>
            <input type="text" name="cake_name" id="cake-name" value="${cake.name}">
            <label for="weight">Weight in kg</label>
            <input type="number" name="weight" id="cake-weight" value="${cake.weight}" required>
            <label for="description">Description</label>
            <input type="text" name="description" id="cake-description" value="${cake.description}" required>
            <label for="cake_price">Price</label>
            <input type="number" name="cake_price" id="cake-price" value="${cake.price}" required>

            <button id="new-change-cake" type="submit">CHANGE</button>
        </div>
    </form>`;

        document.getElementById("form").addEventListener("submit", async (e) => {
            e.preventDefault();
            await patchCake(cake.id);
        });
    }

}
function newIDForm(){
    formHolder.innerHTML = `
    <form class="form" id="cake-id-form">
        <div>
            <label for="cake_id">Cake ID</label>
            <input type="number" min="1" name="cake_id"  id="cake-id" placeholder="" required>
            <button type="submit" id="get-id-btn">GET</button>
        </div>
    </form>`
}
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

    return `
                    <div class="thumb"><img src="images/${cake.id}.jpg" alt="${cake.name}"/></div>
                    <div class="meta">
                        <div>
                            <div class="title">${cake.name}</div>
                            <div class="desc">${cake.description} ${cake.weight}кг</div>
                        </div>
                        <div style="text-align:right">
                            <div class="price">${String(cake.price)} NOK</div>
                        </div>
                    </div>`
}
function findCake(){
    newIDForm();
    document.getElementById("cake-id-form").addEventListener("submit", async (e) => {
        e.preventDefault();

        const id = document.getElementById("cake-id").value;

        const response = await fetch(`http://127.0.0.1:5000/cakes/${id}`);
        const cake = await response.json();
        if (cake.name === undefined){
            result.innerHTML = `<h1>Cake does not found</h1>`
        } else {
            result.innerHTML = `${toHTML(cake)} <div class="btns">  
                            <button class='btns-under-cake' id="edit-btn">EDIT</button>
                            <button class='btns-under-cake' id="delete-btn">DELETE</button>
                        </div>`

            const editBtn = document.getElementById("edit-btn");
            const deleteBtn = document.getElementById("delete-btn");

            editBtn.addEventListener("click", async () => {
                newForm(cake);

            });

            deleteBtn.addEventListener("click", async () => {
                await fetch(`http://127.0.0.1:5000/cakes/admin/${cake.id}?admin=1`, {
                    method: "DELETE"});

                result.innerHTML = "<h1>Deleted</h1>";

        }
        )}
    })
}


async function patchCake(id = null) {
    const updatedCake = {
        name: document.getElementById("cake-name").value,
        weight: document.getElementById("cake-weight").value,
        description: document.getElementById("cake-description").value,
        price: document.getElementById("cake-price").value
    };
    if (id !== null) {
        const response = await fetch(`http://127.0.0.1:5000/cakes/admin/${id}?admin=1`, {
            method: "PATCH",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(updatedCake)
        });

        if (!response.ok) {
            result.innerHTML = "<h1>Error updating cake</h1>";
            return;
        }

        const newCake = await response.json();
        result.innerHTML = `
        <h1>Updated</h1>
        ${toHTML(newCake)}`;
    } else {
        const response = await fetch(`http://127.0.0.1:5000/cakes/admin/?admin=1`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(updatedCake)
        });
        if (!response.ok) {
            result.innerHTML = "<h1>Error adding cake</h1>";
            return;
        }

        const newCake = await response.json();
        result.innerHTML = `
        <h1>Added</h1>
        ${toHTML(newCake)}`;
    }

}
