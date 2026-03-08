# import adsk.core, adsk.fusion, traceback

# def run(context):
#     ui = None
#     try:
#         app = adsk.core.Application.get()
#         ui = app.userInterface

#         design = adsk.fusion.Design.cast(app.activeProduct)
#         if not design:
#             ui.messageBox('Nenhum design ativo encontrado.')
#             return

#         rootComp = design.rootComponent

#         # 1. Criar novo componente 'Cubo_Calibracao'
#         occs = rootComp.occurrences
#         matrix = adsk.core.Matrix3D.create()
#         occ = occs.addNewComponent(matrix)
#         comp = occ.component
#         comp.name = 'Cubo_Calibracao'

#         # 2. Criar sketch no plano XY do novo componente
#         sketches = comp.sketches
#         xyPlane = comp.xYConstructionPlane
#         sketch = sketches.add(xyPlane)
#         sketch.name = 'Sketch_Base'

#         # 3. Desenhar retângulo centralizado 50x50mm (Center Rectangle)
#         # Centro em (0,0), dimensões 50x50mm → metade = 25mm = 2.5cm
#         half = 2.5  # Fusion usa cm internamente
#         lines = sketch.sketchCurves.sketchLines

#         centerRect = lines.addCenterPointRectangle(
#             adsk.core.Point3D.create(0, 0, 0),
#             adsk.core.Point3D.create(half, half, 0)
#         )

#         # 4. Extrudar o perfil 50mm (5cm) para cima
#         prof = sketch.profiles.item(0)

#         extrudes = comp.features.extrudeFeatures
#         extInput = extrudes.createInput(
#             prof,
#             adsk.fusion.FeatureOperations.NewBodyFeatureOperation
#         )

#         distance = adsk.core.ValueInput.createByReal(5.0)  # 5cm = 50mm
#         extInput.setDistanceExtent(False, distance)

#         extrudes.add(extInput)

#         ui.messageBox("✅ 'Cubo_Calibracao' criado com sucesso!\n50mm x 50mm x 50mm")

#     except:
#         if ui:
#             ui.messageBox('Erro:\n' + traceback.format_exc())

# import adsk.core, adsk.fusion, adsk.cam
# import traceback
# import math

# def run(context):
#     ui = None
#     try:
#         app = adsk.core.Application.get()
#         ui  = app.userInterface

#         # ── Design ativo ──────────────────────────────────────────────
#         design = adsk.fusion.Design.cast(app.activeProduct)
#         if not design:
#             ui.messageBox('Nenhum design ativo encontrado.')
#             return

#         # ── Unidades → Milímetros ──────────────────────────────────────
#         design.fusionUnitsManager.distanceDisplayUnits = (
#             adsk.fusion.DistanceUnits.MillimeterDistanceUnits
#         )

#         rootComp = design.rootComponent

#         # ── Novo componente ───────────────────────────────────────────
#         occs   = rootComp.occurrences
#         matrix = adsk.core.Matrix3D.create()
#         occ    = occs.addNewComponent(matrix)
#         comp   = occ.component
#         comp.name = 'Prisma_Triangular_Equilatero'

#         # ── Sketch no plano XZ ────────────────────────────────────────
#         sketches = comp.sketches
#         xzPlane  = comp.xZConstructionPlane
#         sketch   = sketches.add(xzPlane)
#         sketch.name = 'Sketch_Triangulo'

#         # ── Geometria do triângulo equilátero centrado na origem ───────
#         #
#         #  Fusion usa CM internamente.
#         #  Lado = 40 mm = 4 cm
#         #
#         #  Vértices de um triângulo equilátero centrado em (0,0):
#         #
#         #        V0 (topo)
#         #        /\
#         #       /  \
#         #      /    \
#         #    V2──────V1
#         #
#         #  R (circunraio) = lado / √3
#         #  r (inraio)     = lado / (2√3)
#         #
#         #  No plano XZ → coordenadas (x, z).
#         #  Em Point3D   → (x, 0, z)  [y=0 porque estamos no plano XZ]

#         lado = 4.0                          # 40 mm em cm
#         R    = lado / math.sqrt(3)          # circunraio ≈ 2.309 cm

#         # Ângulos: 90°, 210°, 330°  (vértice do topo em 90°)
#         angulos = [90, 210, 330]
#         vertices = [
#             adsk.core.Point3D.create(
#                 R * math.cos(math.radians(a)),  # x
#                 0,                              # y (plano XZ → y fixo em 0)
#                 R * math.sin(math.radians(a))   # z
#             )
#             for a in angulos
#         ]

#         # ── Desenhar os 3 lados ───────────────────────────────────────
#         lines = sketch.sketchCurves.sketchLines
#         lines.addByTwoPoints(vertices[0], vertices[1])
#         lines.addByTwoPoints(vertices[1], vertices[2])
#         lines.addByTwoPoints(vertices[2], vertices[0])

#         # ── Selecionar o perfil fechado ───────────────────────────────
#         if sketch.profiles.count == 0:
#             ui.messageBox('Nenhum perfil fechado encontrado no sketch.')
#             return
#         prof = sketch.profiles.item(0)

#         # ── Extrusão de 60 mm (6 cm) ──────────────────────────────────
#         extrudes  = comp.features.extrudeFeatures
#         extInput  = extrudes.createInput(
#             prof,
#             adsk.fusion.FeatureOperations.NewBodyFeatureOperation
#         )

#         distancia = adsk.core.ValueInput.createByReal(6.0)   # 60 mm = 6 cm
#         extInput.setDistanceExtent(False, distancia)

#         extrudes.add(extInput)

#         ui.messageBox(
#             "✅ Prisma Triangular Equilátero criado!\n\n"
#             "  • Lado do triângulo : 40 mm\n"
#             "  • Altura da extrusão : 60 mm\n"
#             "  • Plano da base      : XZ\n"
#             "  • Centro             : Origem (0, 0, 0)"
#         )

#     except:
#         if ui:
#             ui.messageBox('Erro inesperado:\n' + traceback.format_exc())

# import adsk.core, adsk.fusion
# import traceback

# def run(context):
#     ui = None
#     try:
#         app = adsk.core.Application.get()
#         ui  = app.userInterface

#         # ── Design ativo ──────────────────────────────────────────────
#         design = adsk.fusion.Design.cast(app.activeProduct)
#         if not design:
#             ui.messageBox('Nenhum design ativo encontrado.')
#             return

#         # ── Unidades → Milímetros ─────────────────────────────────────
#         design.fusionUnitsManager.distanceDisplayUnits = (
#             adsk.fusion.DistanceUnits.MillimeterDistanceUnits
#         )

#         rootComp = design.rootComponent

#         # ── Novo componente ───────────────────────────────────────────
#         occs   = rootComp.occurrences
#         matrix = adsk.core.Matrix3D.create()
#         occ    = occs.addNewComponent(matrix)
#         comp   = occ.component
#         comp.name = 'Cilindro_Tecnico'

#         # ═════════════════════════════════════════════════════════════
#         # ETAPA 1 — Sketch: círculo Ø30 mm no plano XY
#         # ═════════════════════════════════════════════════════════════
#         sketches = comp.sketches
#         xyPlane  = comp.xYConstructionPlane
#         sketch   = sketches.add(xyPlane)
#         sketch.name = 'Sketch_Circulo'

#         #  Raio = 15 mm = 1.5 cm  (Fusion usa CM internamente)
#         raio   = 1.5
#         origem = adsk.core.Point3D.create(0, 0, 0)
#         sketch.sketchCurves.sketchCircles.addByCenterRadius(origem, raio)

#         # ═════════════════════════════════════════════════════════════
#         # ETAPA 2 — Extrusão de 100 mm (10 cm)
#         # ═════════════════════════════════════════════════════════════
#         if sketch.profiles.count == 0:
#             ui.messageBox('Nenhum perfil encontrado no sketch.')
#             return

#         prof     = sketch.profiles.item(0)
#         extrudes = comp.features.extrudeFeatures
#         extInput = extrudes.createInput(
#             prof,
#             adsk.fusion.FeatureOperations.NewBodyFeatureOperation
#         )

#         altura = adsk.core.ValueInput.createByReal(10.0)   # 100 mm = 10 cm
#         extInput.setDistanceExtent(False, altura)
#         extFeature = extrudes.add(extInput)

#         # ── Corpo gerado ──────────────────────────────────────────────
#         if extFeature.bodies.count == 0:
#             ui.messageBox('Extrusão não gerou nenhum corpo.')
#             return
#         corpo = extFeature.bodies.item(0)

#         # ═════════════════════════════════════════════════════════════
#         # ETAPA 3 — Identificar arestas circulares (superior e inferior)
#         #
#         #  Estratégia:
#         #  • Percorre todas as arestas do corpo
#         #  • Filtra apenas arestas do tipo Circle3D  (aresta circular fechada)
#         #  • Resultado: exatamente 2 arestas — base e topo do cilindro
#         # ═════════════════════════════════════════════════════════════
#         arestas_circulares = adsk.core.ObjectCollection.create()

#         for i in range(corpo.edges.count):
#             aresta = corpo.edges.item(i)
#             geom   = aresta.geometry

#             if isinstance(geom, adsk.core.Circle3D):
#                 arestas_circulares.add(aresta)

#         if arestas_circulares.count != 2:
#             ui.messageBox(
#                 f'Esperado 2 arestas circulares, encontrado: '
#                 f'{arestas_circulares.count}.\nFillet cancelado.'
#             )
#             return

#         # ═════════════════════════════════════════════════════════════
#         # ETAPA 4 — Fillet de 2 mm (0.2 cm) nas 2 arestas
#         # ═════════════════════════════════════════════════════════════
#         fillets  = comp.features.filletFeatures
#         filtInput = fillets.createInput()

#         raio_fillet = adsk.core.ValueInput.createByReal(0.2)  # 2 mm = 0.2 cm

#         filtInput.addConstantRadiusEdgeSet(
#             arestas_circulares,
#             raio_fillet,
#             True    # isTangentChain
#         )
#         filtInput.isRollingBallCorner = True

#         fillets.add(filtInput)

#         # ═════════════════════════════════════════════════════════════
#         # Conclusão
#         # ═════════════════════════════════════════════════════════════
#         ui.messageBox(
#             "✅ Cilindro Técnico gerado com sucesso!\n\n"
#             "  • Diâmetro da base  : 30 mm\n"
#             "  • Altura            : 100 mm\n"
#             "  • Fillet (2 arestas): 2 mm\n"
#             "  • Plano da base     : XY\n"
#             "  • Centro            : Origem (0, 0, 0)"
#         )

#     except:
#         if ui:
#             ui.messageBox('Erro inesperado:\n' + traceback.format_exc())

import adsk.core, adsk.fusion
import traceback

# ═══════════════════════════════════════════════════════════════════
#  CONSTANTES  (CM — Fusion usa CM internamente)
# ═══════════════════════════════════════════════════════════════════
ARO_DIAM_EXT   = 10.4   # 104 mm
ARO_DIAM_INT   = 10.0   # 100 mm
ARO_BASE_H     =  0.3   #   3 mm
ARO_PAREDE_H   =  2.2   #  22 mm
ARO_TOTAL_H    =  ARO_BASE_H + ARO_PAREDE_H   # 2.5 cm = 25 mm

TAMPA_DIAM     =  9.95  #  99.5 mm
TAMPA_H        =  0.4   #   4 mm
PEGADOR_DIAM   =  2.0   #  20 mm
PEGADOR_H      =  2.0   #  20 mm


# ═══════════════════════════════════════════════════════════════════
#  HELPERS
# ═══════════════════════════════════════════════════════════════════

def novo_componente(rootComp, nome):
    occ       = rootComp.occurrences.addNewComponent(adsk.core.Matrix3D.create())
    comp      = occ.component
    comp.name = nome
    return comp


def plano_offset(comp, plano_ref, offset_cm):
    inp = comp.constructionPlanes.createInput()
    inp.setByOffset(plano_ref, adsk.core.ValueInput.createByReal(offset_cm))
    return comp.constructionPlanes.add(inp)


def extrudar_novo_corpo(comp, perfil, dist_cm):
    """Cria um novo corpo sólido."""
    op  = adsk.fusion.FeatureOperations.NewBodyFeatureOperation
    inp = comp.features.extrudeFeatures.createInput(perfil, op)
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(dist_cm))
    return comp.features.extrudeFeatures.add(inp)


def extrudar_corte(comp, perfil, dist_cm, corpo_alvo):
    """
    Extruda com CutFeatureOperation para furar um corpo existente.
    ✅ participantBodies recebe lista Python nativa — não ObjectCollection.
    """
    op  = adsk.fusion.FeatureOperations.CutFeatureOperation
    inp = comp.features.extrudeFeatures.createInput(perfil, op)
    inp.setDistanceExtent(False, adsk.core.ValueInput.createByReal(dist_cm))

    # ✅ CORRETO: lista Python simples, não adsk.core.ObjectCollection
    inp.participantBodies = [corpo_alvo]

    return comp.features.extrudeFeatures.add(inp)


def sketch_circulo(comp, plano, raio_cm):
    sk = comp.sketches.add(plano)
    sk.sketchCurves.sketchCircles.addByCenterRadius(
        adsk.core.Point3D.create(0, 0, 0), raio_cm)
    return sk


# ═══════════════════════════════════════════════════════════════════
#  ARO  —  sólido Ø104 → subtrai furo Ø100 → tubo vazado
# ═══════════════════════════════════════════════════════════════════

def criar_aro(rootComp):
    """
    Vista em corte:
      │██│  vazio Ø100  │██│  ← parede 2 mm
      │██│              │██│    25 mm altura
      │██│              │██│
      └──┘              └──┘
    """
    comp    = novo_componente(rootComp, 'Aro')
    xyPlane = comp.xYConstructionPlane

    # ── PASSO 1: disco sólido Ø104 × 25 mm ───────────────────────
    sk_ext = sketch_circulo(comp, xyPlane, ARO_DIAM_EXT / 2)
    ext    = extrudar_novo_corpo(comp, sk_ext.profiles.item(0), ARO_TOTAL_H)
    corpo  = ext.bodies.item(0)

    # ── PASSO 2: fura o centro Ø100 × 25 mm ──────────────────────
    sk_int = sketch_circulo(comp, xyPlane, ARO_DIAM_INT / 2)
    extrudar_corte(comp, sk_int.profiles.item(0), ARO_TOTAL_H, corpo)

    return comp


# ═══════════════════════════════════════════════════════════════════
#  TAMPA
# ═══════════════════════════════════════════════════════════════════

def criar_tampa(rootComp):
    """
              ┌────┐    ← 24 mm
              │peg.│  Ø20 × 20 mm
    ┌─────────┴────┴────────┐ ← 4 mm
    │    disco  Ø99.5 mm    │   desliza dentro do Aro Ø100
    └───────────────────────┘ ← 0 mm
    """
    comp    = novo_componente(rootComp, 'Tampa')
    xyPlane = comp.xYConstructionPlane

    # ── DISCO Ø99.5 × 4 mm ───────────────────────────────────────
    sk_disco = sketch_circulo(comp, xyPlane, TAMPA_DIAM / 2)
    extrudar_novo_corpo(comp, sk_disco.profiles.item(0), TAMPA_H)

    # ── PEGADOR Ø20 × 20 mm ──────────────────────────────────────
    pl_topo = plano_offset(comp, xyPlane, TAMPA_H)
    sk_peg  = sketch_circulo(comp, pl_topo, PEGADOR_DIAM / 2)
    extrudar_novo_corpo(comp, sk_peg.profiles.item(0), PEGADOR_H)

    return comp


# ═══════════════════════════════════════════════════════════════════
#  ENTRY POINT
# ═══════════════════════════════════════════════════════════════════

def run(context):
    ui = None
    try:
        app    = adsk.core.Application.get()
        ui     = app.userInterface
        design = adsk.fusion.Design.cast(app.activeProduct)

        if not design:
            ui.messageBox('❌ Nenhum design ativo.')
            return

        design.fusionUnitsManager.distanceDisplayUnits = (
            adsk.fusion.DistanceUnits.MillimeterDistanceUnits
        )

        rc = design.rootComponent
        criar_aro(rc)
        criar_tampa(rc)

        ui.messageBox(
            "✅ Prensa de Hambúrguer gerada!\n\n"
            "  ┌─ ARO ──────────────────────────────────┐\n"
            "  │  Disco Ø104 mm - furo Ø100 mm          │\n"
            "  │  Parede : 2 mm | Altura total : 25 mm  │\n"
            "  │  Interior : 100% VAZADO                │\n"
            "  └────────────────────────────────────────┘\n\n"
            "  ┌─ TAMPA ─────────────────────────────────┐\n"
            "  │  Disco  : Ø99.5 mm × 4 mm              │\n"
            "  │  Pegador: Ø20 mm × 20 mm               │\n"
            "  │  Folga c/ Aro : 0.25 mm por lado       │\n"
            "  └────────────────────────────────────────┘"
        )

    except:
        if ui:
            ui.messageBox('Erro inesperado:\n' + traceback.format_exc())