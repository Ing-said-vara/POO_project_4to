import tkinter as tk
from tkinter import ttk, messagebox


class ProductosApp:
    def __init__(self, username):
        self.username = username

        self.root = tk.Tk()
        self.root.title(f"Gestión de productos")
        self.root.geometry("800x500")
        self.root.configure(bg="#f4f4f4")

        self.crear_elementos()

        self.root.mainloop()

    def crear_elementos(self):
        header = tk.Frame(self.root, bg="#0078D7", height=60)
        header.pack(fill="x")

        lbl_user = tk.Label(
            header,
            text=f"Bienvenido {self.username}",
            bg="#0078D7",
            fg="white",
            font=("Arial", 13, "bold")
        )
        lbl_user.pack(side="left", padx=20, pady=10)

        btn_logout = tk.Button(
            header,
            text="Cerrar sesión",
            bg="#FF4C4C",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            command=self.cerrar_sesion
        )
        btn_logout.pack(side="right", padx=20, pady=10)

        frame_principal = tk.Frame(self.root, bg="#f4f4f4")
        frame_principal.pack(fill="both", expand=True, padx=20, pady=10)

        tk.Label(
            frame_principal,
            text="Gestión de Usuarios",
            font=("Arial", 16, "bold"),
            bg="#f4f4f4",
            fg="#333"
        ).pack(pady=10)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview.Heading", background="#0078D7", foreground="white", font=("Arial", 11, "bold"))
        style.configure("Treeview", rowheight=25, font=("Arial", 10))

        self.tree = ttk.Treeview(frame_principal, columns=("ID", "Producto", "Stock", "Precio", "Proveedor", "Marca"), show="headings", height=10)
        self.tree.heading("ID", text="ID")
        self.tree.heading("Producto", text="Producto")
        self.tree.heading("Stock", text="Stock")
        self.tree.heading("Precio", text="Precio")
        self.tree.heading("Proveedor", text="Proveedor")
        self.tree.heading("Marca", text="Marca")
        self.tree.column("ID", width=100, anchor="center")
        self.tree.column("Producto", width=200, anchor="Producto")
        self.tree.column("Stock", text="Stock")
        self.tree.column("Precio", text="Precio")
        self.tree.column("Proveedor", text="Proveedor")
        self.tree.column("Marca", text="Marca")
        self.tree.pack(padx=10, pady=10, fill="x")

        frame_botones = tk.Frame(frame_principal, bg="#f4f4f4")
        frame_botones.pack(pady=10)

        tk.Button(frame_botones, text="Agregar producto", width=20, command=self.agregar_usuarios).pack(side="left", padx=10)
        tk.Button(frame_botones, text="Actualizar producto", width=20, command=self.actualizar_usuarios).pack(side="left", padx=10)
        tk.Button(frame_botones, text="Eliminar producto", width=20, command=self.eliminar_usuarios).pack(side="left", padx=10)

    def ver_productos(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        usuarios = ver_productos()
        for u in usuarios:
            self.tree.insert("", tk.END, values=u)

    def agregar_productos(self):
        def guardar():
            u = entry_user.get().strip()
            p = entry_pass.get().strip()
            if not u or not p:
                messagebox.showwarning("Campos vacíos", "Ingrese usuario y contraseña.")
                return
            if agregar_productos(u, p):
                messagebox.showinfo("Éxito", f"Usuario {u} creado correctamente.")
                self.ver_usuarios()
                ventana.destroy()
            else:
                messagebox.showerror("Error", "No se pudo crear el usuario.")

        ventana = tk.Toplevel(self.root)
        ventana.title("Agregar Usuario")
        ventana.geometry("300x200")
        tk.Label(ventana, text="Usuario").pack(pady=5)
        entry_user = tk.Entry(ventana)
        entry_user.pack(pady=5)
        tk.Label(ventana, text="Contraseña").pack(pady=5)
        entry_pass = tk.Entry(ventana, show="*")
        entry_pass.pack(pady=5)
        tk.Button(ventana, text="Crear usuario", command=guardar).pack(pady=10)

    def actualizar_productos(self):
        seleccion = self.tree.focus()
        if not seleccion:
            messagebox.showwarning("Selección requerida", "Selecciona un usuario para actualizar.")
            return
        values = self.tree.item(seleccion, "values")
        user_id, user_name = values

        ventana = tk.Toplevel(self.root)
        ventana.title("Actualizar Usuario")
        ventana.geometry("300x200")
        tk.Label(ventana, text="Nuevo usuario").pack(pady=5)
        entry_user = tk.Entry(ventana)
        entry_user.insert(0, user_name)
        entry_user.pack(pady=5)
        tk.Label(ventana, text="Nueva contraseña").pack(pady=5)
        entry_pass = tk.Entry(ventana, show="*")
        entry_pass.pack(pady=5)

        def guardar_cambios():
            nuevo_user = entry_user.get().strip()
            nueva_pass = entry_pass.get().strip()
            if not nuevo_user:
                messagebox.showwarning("Campos vacíos", "El usuario no puede estar vacío.")
                return
            if actualizar_usuarios(user_id, nuevo_user, nueva_pass):
                messagebox.showinfo("Éxito", "Usuario actualizado correctamente.")
                self.ver_usuarios()
                ventana.destroy()
            else:
                messagebox.showerror("Error", "No se pudo actualizar el usuario.")

        tk.Button(ventana, text="Guardar cambios", command=guardar_cambios).pack(pady=10)

    def eliminar_productos(self):
        seleccion = self.tree.focus()
        if not seleccion:
            messagebox.showwarning("Selección requerida", "Selecciona un usuario para eliminar.")
            return
        values = self.tree.item(seleccion, "values")
        user_id = values[0]
        confirm = messagebox.askyesno("Confirmar eliminación", "¿Seguro que deseas eliminar este usuario?")
        if confirm:
            if eliminar_productos(user_id):
                messagebox.showinfo("Éxito", "Usuario eliminado correctamente.")
                self.ver_usuarios()
            else:
                messagebox.showerror("Error", "No se pudo eliminar el usuario.")

    def cerrar_sesion(self):
        messagebox.showinfo("Sesión finalizada", f"Hasta pronto, {self.username}.")
        self.root.destroy()


if __name__ == "__main__":
    App = ProductosApp("admin")