# import flet as ft

# def main(page: ft.Page):

#     page.title = "Cadrato de formularios"

#     titulo=ft.Text('bem vindo ao formulario')
#     txt1 = ft.TextField(label="Nome", )
#     txt2 = ft.TextField(label = 'sobrenome')
#     txt3 = ft.TextField(label = 'email')

#     page.add(titulo,txt1,txt2,txt3)

# ft.app(target=main)


import flet as ft

def main(page: ft.Page):
    page.title = "Lista de Tarefas"

    tarefa_input = ft.TextField(label="Nova tarefa", width=300)
    lista = ft.Column()

    def adicionar(e):
        if tarefa_input.value.strip():
          
            tarefa_checkbox = ft.Checkbox(label=tarefa_input.value)

        
            def remover(e):
                lista.controls.remove(linha)
                page.update()

            
            linha = ft.Row(
                controls=[
                    tarefa_checkbox,
                    ft.IconButton(icon=ft.Icons.DELETE, on_click=remover, tooltip="Remover tarefa")
                ]
            )

            lista.controls.append(linha)
            tarefa_input.value = ""
            page.update()

    page.add(
        tarefa_input,
        ft.ElevatedButton("Adicionar", on_click=adicionar),
        lista
    )

ft.app(target=main)







