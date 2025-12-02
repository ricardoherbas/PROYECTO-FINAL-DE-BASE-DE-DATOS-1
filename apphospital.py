import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector


def conexionH():
    conn = mysql.connector.connect(
                host="localhost",
                user="ricardo",
                password="1234",
                database="HOSPITAL"
                )
    return conn

def abrir_especialidad():
    def guardar():
        id_especialidad = entry_id_especialidad.get()
        nombre = entry_nombre.get()
        conexion=conexionH()
        cursor = conexion.cursor()
        cursor.callproc("IngresarEspecialidad", [nombre])
        conexion.commit()
        conexion.close()
        tabla.insert("", "end", values=(id_especialidad, nombre))
        messagebox.showinfo("Guardar", f"Especialidad guardada:\nID: {id_especialidad}, Nombre: {nombre}")

    def eliminar():
        seleccionado = tabla.selection()
        if seleccionado:
            valores = tabla.item(seleccionado, "values")
            id_especialidad = valores[0]

            try:
                conexion=conexionH()
                cursor = conexion.cursor()
                cursor.callproc("EliminarEspecialidad", [id_especialidad])
                conexion.commit()
                conexion.close()

                tabla.delete(seleccionado)

                messagebox.showinfo("Eliminar", f"Especialidad con ID {id_especialidad} eliminada de la base de datos")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo eliminar:\n{e}")
        else:
            messagebox.showwarning("Eliminar", "Seleccione una especialidad en la tabla")


    def ver_tabla():
        try:
            conexion=conexionH()
            cursor = conexion.cursor()
            cursor.callproc("Ver_Especialidad")

            for item in tabla.get_children():
                tabla.delete(item)

            for result in cursor.stored_results():
                for row in result.fetchall():
                    tabla.insert("", "end", values=row)

            conexion.close()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar la tabla:\n{e}")

    vespecialidad = tk.Tk()
    vespecialidad.title("Especialidad")
    vespecialidad.geometry("600x400")

    vespecialidad.grid_rowconfigure(0, weight=1)
    vespecialidad.grid_columnconfigure(0, weight=1)
    vespecialidad.grid_columnconfigure(1, weight=1)

    frame_form = tk.Frame(vespecialidad)
    frame_form.grid(row=0, column=0, padx=20, pady=20, sticky="n")

    tk.Label(frame_form, text="ID Especialidad:").grid(row=0, column=0, sticky="e", pady=5)
    entry_id_especialidad = tk.Entry(frame_form, width=30)
    entry_id_especialidad.grid(row=0, column=1, pady=5)

    tk.Label(frame_form, text="Nombre:").grid(row=1, column=0, sticky="e", pady=5)
    entry_nombre = tk.Entry(frame_form, width=30)
    entry_nombre.grid(row=1, column=1, pady=5)

    tk.Label(frame_form, text="").grid(row=2, column=0, sticky="e", pady=5)
    tk.Label(frame_form, text=f"------------\n'PARA ELIMINAR \nSELECCIONE \nEN LA TABLA'\nsolo elimina si\nno esta en uso\n------------").grid(row=3, column=0, sticky="e", pady=5)

    frame_tabla = tk.Frame(vespecialidad)
    frame_tabla.grid(row=0, column=1, padx=20, pady=20, sticky="n")

    columnas = ("ID Especialidad", "Nombre")
    tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=10)

    for col in columnas:
        tabla.heading(col, text=col)
        tabla.column(col, width=200)

    tabla.pack()

    frame_botones = tk.Frame(vespecialidad)
    frame_botones.grid(row=1, column=0, columnspan=2, pady=20)

    tk.Button(frame_botones, text="Guardar", command=guardar, bg="lightgreen", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Eliminar", command=eliminar, bg="tomato", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Ver Tabla", command=ver_tabla, bg="orange", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Cerrar", command=vespecialidad.destroy, bg="gray", width=12).pack(side="left", padx=5)
    
    vespecialidad.mainloop()

def abrir_horario():
    def guardar():
        id_horario = entry_id_horario.get()
        hora = entry_hora.get()

        try:
            conexion=conexionH()
            cursor = conexion.cursor()
            cursor.callproc("IngresarHorario", [hora])
            conexion.commit()
            conexion.close()

            tabla.insert("", "end", values=(id_horario, hora))

            messagebox.showinfo("Guardar", f"Horario guardado en la base de datos:\nID: {id_horario}, Hora: {hora}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el horario:\n{e}")

    def eliminar():
        seleccionado = tabla.selection()
        if seleccionado:
            valores = tabla.item(seleccionado, "values")
            id_horario = valores[0]

            try:
                conexion=conexionH()
                cursor = conexion.cursor()
                cursor.callproc("EliminarHorario", [id_horario])
                conexion.commit()
                conexion.close()

                tabla.delete(seleccionado)

                messagebox.showinfo("Eliminar", f"Horario con ID {id_horario} eliminado de la base de datos")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo eliminar:\n{e}")
        else:
            messagebox.showwarning("Eliminar", "Seleccione un horario en la tabla")

    
    def ver_tabla():
        try:
            conexion=conexionH()
            cursor = conexion.cursor()
            cursor.callproc("Ver_Horario")

            for item in tabla.get_children():
                tabla.delete(item)

            for result in cursor.stored_results():
                for row in result.fetchall():
                    tabla.insert("", "end", values=row)

            conexion.close()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar la tabla:\n{e}")

    vhorario = tk.Tk()
    vhorario.title("Horario")
    vhorario.geometry("600x400")

    vhorario.grid_rowconfigure(0, weight=1)
    vhorario.grid_columnconfigure(0, weight=1)
    vhorario.grid_columnconfigure(1, weight=1)

    frame_form = tk.Frame(vhorario)
    frame_form.grid(row=0, column=0, padx=20, pady=20, sticky="n")

    tk.Label(frame_form, text="ID Horario:").grid(row=0, column=0, sticky="e", pady=5)
    entry_id_horario = tk.Entry(frame_form, width=30)
    entry_id_horario.grid(row=0, column=1, pady=5)

    tk.Label(frame_form, text="Hora:").grid(row=1, column=0, sticky="e", pady=5)
    entry_hora = tk.Entry(frame_form, width=30)
    entry_hora.grid(row=1, column=1, pady=5)

    tk.Label(frame_form, text="").grid(row=2, column=0, sticky="e", pady=5)
    tk.Label(frame_form, text=f"------------\n'PARA ELIMINAR \nSELECCIONE \nEN LA TABLA'\nsolo elimina si\nno esta en uso\n------------").grid(row=3, column=0, sticky="e", pady=5)

    frame_tabla = tk.Frame(vhorario)
    frame_tabla.grid(row=0, column=1, padx=20, pady=20, sticky="n")

    columnas = ("ID Horario", "Hora")
    tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=10)

    for col in columnas:
        tabla.heading(col, text=col)
        tabla.column(col, width=150)

    tabla.pack()

    frame_botones = tk.Frame(vhorario)
    frame_botones.grid(row=1, column=0, columnspan=2, pady=20)

    tk.Button(frame_botones, text="Guardar", command=guardar, bg="lightgreen", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Eliminar", command=eliminar, bg="tomato", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Ver Tabla", command=ver_tabla, bg="orange", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Cerrar", command=vhorario.destroy, bg="gray", width=12).pack(side="left", padx=5)

    vhorario.mainloop()

def abrir_medico():
    def guardar():
        id_medico = entry_id_medico.get()
        nombre = entry_nombre.get()
        apellido = entry_apellido.get()
        dni = entry_dni.get()
        matricula = entry_matricula.get()
        telefono = entry_telefono.get()
        id_especialista = entry_id_especialista.get()

        try:
            conexion=conexionH()
            cursor = conexion.cursor()
            cursor.callproc("IngresarMedico", [nombre, apellido, dni, matricula, telefono, id_especialista])
            conexion.commit()
            conexion.close()

            tabla.insert("", "end", values=(id_medico, nombre, apellido, dni, matricula, telefono, id_especialista))

            messagebox.showinfo("Guardar", f"Médico guardado:\nID: {id_medico}, Nombre: {nombre} {apellido}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el médico:\n{e}")

    def eliminar():
        seleccionado = tabla.selection()
        if seleccionado:
            valores = tabla.item(seleccionado, "values")
            id_medico = valores[0]   # el primer campo es el ID

            try:
                conexion=conexionH()
                cursor = conexion.cursor()
                cursor.callproc("EliminarMedico", [id_medico])
                conexion.commit()
                conexion.close()

                tabla.delete(seleccionado)

                messagebox.showinfo("Eliminar", f"Médico con ID {id_medico} eliminado de la base de datos")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo eliminar el médico:\n{e}")
        else:
            messagebox.showwarning("Eliminar", "Seleccione un médico en la tabla")

    def actualizar():
        seleccionado = tabla.selection()
        if seleccionado:
            id_medico = entry_id_medico.get()
            nombre = entry_nombre.get()
            apellido = entry_apellido.get()
            dni = entry_dni.get()
            matricula = entry_matricula.get()
            telefono = entry_telefono.get()
            id_especialista = entry_id_especialista.get()

            try:
                conexion=conexionH()
                cursor = conexion.cursor()
                cursor.callproc("ActualizarMedico", [nombre, apellido, dni, matricula, telefono, id_especialista])
                conexion.commit()
                conexion.close()

                tabla.item(seleccionado, values=(id_medico, nombre, apellido, dni, matricula, telefono, id_especialista))

                messagebox.showinfo("Actualizar", f"Médico actualizado:\nID: {id_medico}, Nombre: {nombre} {apellido}")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo actualizar el médico:\n{e}")
        else:
            messagebox.showwarning("Actualizar", "Seleccione un médico en la tabla")

    def ver_tabla():
        try:
            conexion=conexionH()
            cursor = conexion.cursor()
            cursor.callproc("Ver_Medico")

            for item in tabla.get_children():
                tabla.delete(item)

            for result in cursor.stored_results():
                for row in result.fetchall():
                    tabla.insert("", "end", values=row)

            conexion.close()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar la tabla de médicos:\n{e}")

    vmedico = tk.Tk()
    vmedico.title("Médico")
    vmedico.geometry("900x450")

    vmedico.grid_rowconfigure(0, weight=1)
    vmedico.grid_columnconfigure(0, weight=1)
    vmedico.grid_columnconfigure(1, weight=1)

    frame_form = tk.Frame(vmedico)
    frame_form.grid(row=0, column=0, padx=20, pady=20, sticky="n")

    tk.Label(frame_form, text="ID Médico:").grid(row=0, column=0, sticky="e", pady=5)
    entry_id_medico = tk.Entry(frame_form, width=70)
    entry_id_medico.grid(row=0, column=1, pady=5)

    tk.Label(frame_form, text="Nombre:").grid(row=1, column=0, sticky="e", pady=5)
    entry_nombre = tk.Entry(frame_form, width=70)
    entry_nombre.grid(row=1, column=1, pady=5)

    tk.Label(frame_form, text="Apellido:").grid(row=2, column=0, sticky="e", pady=5)
    entry_apellido = tk.Entry(frame_form, width=70)
    entry_apellido.grid(row=2, column=1, pady=5)

    tk.Label(frame_form, text="DNI:").grid(row=3, column=0, sticky="e", pady=5)
    entry_dni = tk.Entry(frame_form, width=70)
    entry_dni.grid(row=3, column=1, pady=5)

    tk.Label(frame_form, text="Matrícula:").grid(row=4, column=0, sticky="e", pady=5)
    entry_matricula = tk.Entry(frame_form, width=70)
    entry_matricula.grid(row=4, column=1, pady=5)

    tk.Label(frame_form, text="Teléfono:").grid(row=5, column=0, sticky="e", pady=5)
    entry_telefono = tk.Entry(frame_form, width=70)
    entry_telefono.grid(row=5, column=1, pady=5)

    tk.Label(frame_form, text="ID Especialista:").grid(row=6, column=0, sticky="e", pady=5)
    entry_id_especialista = tk.Entry(frame_form, width=70)
    entry_id_especialista.grid(row=6, column=1, pady=5)

    tk.Label(frame_form, text=f"------------\n'PARA ELIMINAR \nSELECCIONE \nEN LA TABLA'\nsolo elimina si\nno esta en uso\n------------").grid(row=7, column=0, sticky="e", pady=5)

    frame_tabla = tk.Frame(vmedico)
    frame_tabla.grid(row=0, column=1, padx=20, pady=20, sticky="n")

    columnas = ("ID Médico", "Nombre", "Apellido", "DNI", "Matrícula", "Teléfono", "ID Especialista")
    tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=15)

    for col in columnas:
        tabla.heading(col, text=col)
        tabla.column(col, width=100)

    tabla.pack()

    frame_botones = tk.Frame(vmedico)
    frame_botones.grid(row=1, column=0, columnspan=2, pady=20)

    tk.Button(frame_botones, text="Guardar", command=guardar, bg="lightgreen", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Actualizar", command=actualizar, bg="lightblue", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Eliminar", command=eliminar, bg="tomato", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Ver Tabla", command=ver_tabla, bg="orange", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Cerrar", command=vmedico.destroy, bg="gray", width=12).pack(side="left", padx=5)

    vmedico.mainloop()

def abrir_paciente():
    def guardar():
        id_paciente = entry_id_paciente.get()
        nombre = entry_nombre.get()
        apellido = entry_apellido.get()
        dni = entry_dni.get()
        telefono = entry_telefono.get()
        direccion = entry_direccion.get()

        try:
            conexion=conexionH()
            cursor = conexion.cursor()
            cursor.callproc("IngresarPaciente", [nombre, apellido, dni, telefono, direccion])
            conexion.commit()
            conexion.close()

            tabla.insert("", "end", values=(id_paciente, nombre, apellido, dni, telefono, direccion))

            messagebox.showinfo("Guardar", f"Paciente guardado:\nID: {id_paciente}, Nombre: {nombre} {apellido}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el paciente:\n{e}")

    def eliminar():
        seleccionado = tabla.selection()
        if seleccionado:
            valores = tabla.item(seleccionado, "values")
            id_paciente = valores[0]   # el primer campo es el ID

            try:
                conexion=conexionH()
                cursor = conexion.cursor()
                cursor.callproc("EliminarPaciente", [id_paciente])
                conexion.commit()
                conexion.close()

                tabla.delete(seleccionado)

                messagebox.showinfo("Eliminar", f"Paciente con ID {id_paciente} eliminado de la base de datos")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo eliminar el paciente:\n{e}")
        else:
            messagebox.showwarning("Eliminar", "Seleccione un paciente en la tabla")

    def actualizar():
        seleccionado = tabla.selection()
        if seleccionado:
            id_paciente = entry_id_paciente.get()
            nombre = entry_nombre.get()
            apellido = entry_apellido.get()
            dni = entry_dni.get()
            telefono = entry_telefono.get()
            direccion = entry_direccion.get()

            try:
                conexion=conexionH()
                cursor = conexion.cursor()
                cursor.callproc("ActualizarPaciente", [nombre, apellido, dni, telefono, direccion])
                conexion.commit()
                conexion.close()

                tabla.item(seleccionado, values=(id_paciente, nombre, apellido, dni, telefono, direccion))

                messagebox.showinfo("Actualizar", f"Paciente actualizado:\nID: {id_paciente}, Nombre: {nombre} {apellido}")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo actualizar el paciente:\n{e}")
        else:
            messagebox.showwarning("Actualizar", "Seleccione un paciente en la tabla")

    def ver_tabla():
        try:
            conexion=conexionH()
            cursor = conexion.cursor()
            cursor.callproc("Ver_Paciente")

            for item in tabla.get_children():
                tabla.delete(item)

            for result in cursor.stored_results():
                for row in result.fetchall():
                    tabla.insert("", "end", values=row)

            conexion.close()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar la tabla de pacientes:\n{e}")

    vpaciente = tk.Tk()
    vpaciente.title("Paciente")
    vpaciente.geometry("900x450")

    vpaciente.grid_rowconfigure(0, weight=1)
    vpaciente.grid_columnconfigure(0, weight=1)
    vpaciente.grid_columnconfigure(1, weight=1)

    frame_form = tk.Frame(vpaciente)
    frame_form.grid(row=0, column=0, padx=20, pady=20, sticky="n")

    tk.Label(frame_form, text="ID Paciente:").grid(row=0, column=0, sticky="e", pady=5)
    entry_id_paciente = tk.Entry(frame_form, width=70)
    entry_id_paciente.grid(row=0, column=1, pady=5)

    tk.Label(frame_form, text="Nombre:").grid(row=1, column=0, sticky="e", pady=5)
    entry_nombre = tk.Entry(frame_form, width=70)
    entry_nombre.grid(row=1, column=1, pady=5)

    tk.Label(frame_form, text="Apellido:").grid(row=2, column=0, sticky="e", pady=5)
    entry_apellido = tk.Entry(frame_form, width=70)
    entry_apellido.grid(row=2, column=1, pady=5)

    tk.Label(frame_form, text="DNI:").grid(row=3, column=0, sticky="e", pady=5)
    entry_dni = tk.Entry(frame_form, width=70)
    entry_dni.grid(row=3, column=1, pady=5)

    tk.Label(frame_form, text="Teléfono:").grid(row=4, column=0, sticky="e", pady=5)
    entry_telefono = tk.Entry(frame_form, width=70)
    entry_telefono.grid(row=4, column=1, pady=5)

    tk.Label(frame_form, text="Fecha de nacimiento:").grid(row=5, column=0, sticky="e", pady=5)
    entry_fecha_nacimiento = tk.Entry(frame_form, width=70)
    entry_fecha_nacimiento.grid(row=5, column=1, pady=5)

    tk.Label(frame_form, text="Dirección:").grid(row=6, column=0, sticky="e", pady=5)
    entry_direccion = tk.Entry(frame_form, width=70)
    entry_direccion.grid(row=6, column=1, pady=5)

    tk.Label(frame_form, text=f"------------\n'PARA ELIMINAR \nSELECCIONE \nEN LA TABLA'\nsolo elimina si\nno esta en uso\n------------").grid(row=7, column=0, sticky="e", pady=5)

    frame_tabla = tk.Frame(vpaciente)
    frame_tabla.grid(row=0, column=1, padx=20, pady=20, sticky="n")

    columnas = ("ID Paciente", "Nombre", "Apellido", "DNI", "Teléfono", "Fecha Nacimiento", "Dirección")
    tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=15)

    for col in columnas:
        tabla.heading(col, text=col)
        tabla.column(col, width=140)

    tabla.pack()

    frame_botones = tk.Frame(vpaciente)
    frame_botones.grid(row=1, column=0, columnspan=2, pady=20)

    tk.Button(frame_botones, text="Guardar", command=guardar, bg="lightgreen", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Actualizar", command=actualizar, bg="lightblue", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Eliminar", command=eliminar, bg="tomato", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Ver Tabla", command=ver_tabla, bg="orange", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Cerrar", command=vpaciente.destroy, bg="gray", width=12).pack(side="left", padx=5)

    vpaciente.mainloop()

def abrir_turno():
    def guardar():
        id_turno = entry_id_turno.get()
        id_paciente = entry_id_paciente.get()
        id_medico = entry_id_medico.get()
        id_horario = entry_id_horario.get()
        fecha = entry_fecha.get()  
        estado=entry_estado.get()
        motivo=entry_motivo.get()

        try:
            conexion=conexionH()
            cursor = conexion.cursor()
            cursor.callproc("IngresarTurno", [id_paciente, id_medico, id_horario, fecha,estado,motivo])
            conexion.commit()
            conexion.close()

            tabla.insert("", "end", values=(id_turno, id_paciente, id_medico, id_horario, fecha,estado,motivo))

            messagebox.showinfo("Guardar", f"Turno guardado:\nID: {id_turno}, Paciente: {id_paciente}, Médico: {id_medico}, Fecha: {fecha}, Estado: {estado}, Motivo: {motivo}")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo guardar el turno:\n{e}")

    def eliminar():
        seleccionado = tabla.selection()
        if seleccionado:
            valores = tabla.item(seleccionado, "values")
            id_turno = valores[0]   # el primer campo es el ID

            try:
                conexion=conexionH()
                cursor = conexion.cursor()
                cursor.callproc("EliminarTurno", [id_turno])
                conexion.commit()
                conexion.close()

                tabla.delete(seleccionado)

                messagebox.showinfo("Eliminar", f"Turno con ID {id_turno} eliminado de la base de datos")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo eliminar el turno:\n{e}")
        else:
            messagebox.showwarning("Eliminar", "Seleccione un turno en la tabla")

    def cancelar():
        seleccionado = tabla.selection()
        if seleccionado:
            valores = tabla.item(seleccionado, "values")
            id_turno = valores[0]   # el primer campo es el ID

            try:
                conexion=conexionH()
                cursor = conexion.cursor()
                cursor.callproc("CancelarTurno", [id_turno])
                conexion.commit()
                conexion.close()

                nuevos_valores = list(valores)
                nuevos_valores[5] = "Cancelado"

                tabla.item(seleccionado, values=nuevos_valores)

                messagebox.showinfo("Cancelar", f"Turno con ID {id_turno} marcado como Cancelado")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cancelar el turno:\n{e}")
        else:
            messagebox.showwarning("Cancelar", "Seleccione un turno en la tabla")

    def ver_tabla():
        try:
            conexion=conexionH()
            cursor = conexion.cursor()
            cursor.callproc("Ver_Turno")

            for item in tabla.get_children():
                tabla.delete(item)

            for result in cursor.stored_results():
                for row in result.fetchall():
                    tabla.insert("", "end", values=row)

            conexion.close()
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar la tabla de turnos:\n{e}")

    def abrir_buscador():
        def buscar_por_medico():
            id_medico = entry_medico.get()
            try:
                conexion=conexionH()
                cursor = conexion.cursor()
                cursor.callproc("Ver_Turno_del_Medico_Completo",[id_medico])

                for item in tabla.get_children():
                    tabla.delete(item)

                for result in cursor.stored_results():
                    for row in result.fetchall():
                        tabla.insert("", "end", values=row)

                conexion.close()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cargar la tabla de pacientes:\n{e}")


        def buscar_por_paciente():
            id_paciente = entry_paciente.get()
            try:
                conexion=conexionH()
                cursor = conexion.cursor()
                cursor.callproc("Ver_Turno_del_Paciente_Completo",[id_paciente])

                for item in tabla.get_children():
                    tabla.delete(item)

                for result in cursor.stored_results():
                    for row in result.fetchall():
                        tabla.insert("", "end", values=row)

                conexion.close()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cargar la tabla de pacientes:\n{e}")


        def buscar_por_medico_fecha():
            id_medico = entry_medico.get()
            fecha = entry_fecha.get()
            try:
                conexion=conexionH()
                cursor = conexion.cursor()
                cursor.callproc("Ver_Turno_del_Medico_Por_Fecha",[id_medico,fecha])

                for item in tabla.get_children():
                    tabla.delete(item)

                for result in cursor.stored_results():
                    for row in result.fetchall():
                        tabla.insert("", "end", values=row)

                conexion.close()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cargar la tabla de pacientes:\n{e}")


        def buscar_por_paciente_fecha():
            id_paciente = entry_paciente.get()
            fecha = entry_fecha.get()
            try:
                conexion=conexionH()
                cursor = conexion.cursor()
                cursor.callproc("Ver_Turno_del_Paciente_Por_Fecha",[id_paciente,fecha])

                for item in tabla.get_children():
                    tabla.delete(item)

                for result in cursor.stored_results():
                    for row in result.fetchall():
                        tabla.insert("", "end", values=row)

                conexion.close()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cargar la tabla de pacientes:\n{e}")
            
        vbuscador = tk.Tk()
        vbuscador.title("Consulta de Turnos")
        vbuscador.geometry("900x500")

        vbuscador.grid_rowconfigure(0, weight=0)  
        vbuscador.grid_rowconfigure(1, weight=1)  
        vbuscador.grid_rowconfigure(2, weight=0)  
        vbuscador.grid_columnconfigure(0, weight=1)
        vbuscador.grid_columnconfigure(1, weight=1)

        frame_form = tk.Frame(vbuscador)
        frame_form.grid(row=0, column=0, columnspan=2, padx=20, pady=10, sticky="ew")

        tk.Label(frame_form, text="ID Médico:").grid(row=0, column=0, sticky="e", pady=5)
        entry_medico = tk.Entry(frame_form, width=40)
        entry_medico.grid(row=0, column=1, pady=5)

        tk.Label(frame_form, text="ID Paciente:").grid(row=1, column=0, sticky="e", pady=5)
        entry_paciente = tk.Entry(frame_form, width=40)
        entry_paciente.grid(row=1, column=1, pady=5)

        tk.Label(frame_form, text="Fecha:").grid(row=2, column=0, sticky="e", pady=5)
        entry_fecha = tk.Entry(frame_form, width=40)
        entry_fecha.grid(row=2, column=1, pady=5)

        frame_tabla = tk.Frame(vbuscador)
        frame_tabla.grid(row=1, column=0, columnspan=2, padx=30, pady=20, sticky="nsew")

        columnas = ("ID Turno", "ID Horario", "ID Paciente", "ID Médico", "Fecha", "Estado","Motivo", "Hora", "Nombre_paciente", "Apellido_paciente","Nombre_medico", "Apellido_medico")
        tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=15)

        for col in columnas:
            tabla.heading(col, text=col)
            tabla.column(col, width=100)

        tabla.pack(fill="both", expand=True)

        frame_botones = tk.Frame(vbuscador)
        frame_botones.grid(row=2, column=0, columnspan=2, pady=20)

        tk.Button(frame_botones, text="Por ID Médico", command=buscar_por_medico, bg="lightblue", width=15).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Por ID Paciente", command=buscar_por_paciente, bg="lightblue", width=15).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Por ID Médico y Fecha", command=buscar_por_medico_fecha, bg="lightblue", width=18).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Por ID Paciente y Fecha", command=buscar_por_paciente_fecha, bg="lightblue", width=18).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Cerrar", command=vbuscador.destroy, bg="gray", width=12).pack(side="left", padx=5)

        vbuscador.mainloop()

    vturno = tk.Tk()
    vturno.title("Turno")
    vturno.geometry("900x400")

    vturno.grid_rowconfigure(0, weight=1)
    vturno.grid_columnconfigure(0, weight=1)
    vturno.grid_columnconfigure(1, weight=1)

    frame_form = tk.Frame(vturno)
    frame_form.grid(row=0, column=0, padx=20, pady=20, sticky="n")

    tk.Label(frame_form, text="ID Turno:").grid(row=0, column=0, sticky="e", pady=5)
    entry_id_turno = tk.Entry(frame_form, width=70)
    entry_id_turno.grid(row=0, column=1, pady=5)

    tk.Label(frame_form, text="ID Horario:").grid(row=1, column=0, sticky="e", pady=5)
    entry_id_horario = tk.Entry(frame_form, width=70)
    entry_id_horario.grid(row=1, column=1, pady=5)

    tk.Label(frame_form, text="ID Paciente:").grid(row=2, column=0, sticky="e", pady=5)
    entry_id_paciente = tk.Entry(frame_form, width=70)
    entry_id_paciente.grid(row=2, column=1, pady=5)

    tk.Label(frame_form, text="ID Médico:").grid(row=3, column=0, sticky="e", pady=5)
    entry_id_medico = tk.Entry(frame_form, width=70)
    entry_id_medico.grid(row=3, column=1, pady=5)

    tk.Label(frame_form, text="Fecha:").grid(row=4, column=0, sticky="e", pady=5)
    entry_fecha = tk.Entry(frame_form, width=70)
    entry_fecha.grid(row=4, column=1, pady=5)

    tk.Label(frame_form, text="Estado:").grid(row=5, column=0, sticky="e", pady=5)
    entry_estado = tk.Entry(frame_form, width=70)
    entry_estado.grid(row=5, column=1, pady=5)

    tk.Label(frame_form, text="Motivo:").grid(row=6, column=0, sticky="e", pady=5)
    entry_motivo = tk.Entry(frame_form, width=70)
    entry_motivo.grid(row=6, column=1, pady=5)

    tk.Label(frame_form, text=f"------------\n'PARA ELIMINAR \nSELECCIONE \nEN LA TABLA'\n------------").grid(row=7, column=0, sticky="e", pady=5)

    frame_tabla = tk.Frame(vturno)
    frame_tabla.grid(row=0, column=1, padx=30, pady=20, sticky="n")

    columnas = ("ID Turno", "ID Horario", "ID Paciente", "ID Médico", "Fecha", "Estado", "Motivo")
    tabla = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=15)

    for col in columnas:
        tabla.heading(col, text=col)
        tabla.column(col, width=100)

    tabla.pack()

    frame_botones = tk.Frame(vturno)
    frame_botones.grid(row=1, column=0, columnspan=2, pady=20)

    tk.Button(frame_botones, text="Guardar", command=guardar, bg="lightgreen", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Cancelar", command=cancelar, bg="lightblue", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Eliminar", command=eliminar, bg="tomato", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Ver Tabla", command=ver_tabla, bg="orange", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Cerrar", command=vturno.destroy, bg="gray", width=12).pack(side="left", padx=5)
    tk.Button(frame_botones, text="Buscador", command=abrir_buscador, bg="lightyellow", width=12).pack(side="left", padx=5)

    vturno.mainloop()

root = tk.Tk()
root.title("Menú Principal")
root.geometry("400x400")

tk.Label(root, text="Hospital el Milagroso", font=("Arial", 16)).pack(pady=20)

tk.Button(root, text="Especialidad", width=20, command=abrir_especialidad).pack(pady=5)
tk.Button(root, text="Horario", width=20, command=abrir_horario).pack(pady=5)
tk.Button(root, text="Médico", width=20, command=abrir_medico).pack(pady=5)
tk.Button(root, text="Paciente", width=20, command=abrir_paciente).pack(pady=5)
tk.Button(root, text="Turno", width=20, command=abrir_turno).pack(pady=5)

tk.Button(root, text="Cerrar", width=20, command=root.destroy, bg="gray").pack(pady=20)

root.mainloop()