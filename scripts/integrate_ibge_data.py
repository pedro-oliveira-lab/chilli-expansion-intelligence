import csv

# Caminhos das bases tratadas
localities_path = "data/processed/ibge_localities.csv"
population_path = "data/processed/ibge_population.csv"

# Carregar a base territorial
with open(localities_path, "r", encoding="utf-8-sig") as file:
    localities = list(csv.DictReader(file))

# Carregar a base populacional
with open(population_path, "r", encoding="utf-8-sig") as file:
    population = list(csv.DictReader(file))

# Criar conjuntos de códigos municipais
locality_codes = set()
population_codes = set()

for municipality in localities:
    locality_codes.add(municipality["ibge_code"])

for municipality in population:
    population_codes.add(municipality["ibge_code"])

# Comparar os códigos municipais
matched_codes = locality_codes & population_codes
only_localities = locality_codes - population_codes
only_population = population_codes - locality_codes

# Validar compatibilidade
if (
    not localities
    or not population
    or only_localities
    or only_population
    or len(locality_codes) != len(localities)
    or len(population_codes) != len(population)
):
    raise ValueError("Bases incompatíveis para integração.")

coverage = len(matched_codes) / len(locality_codes) * 100

print("\n--- AUDITORIA DE INTEGRAÇÃO ---")
print(f"Municípios correspondentes: {len(matched_codes)}")
print(f"Cobertura territorial: {coverage:.2f}%")

# Criar índice populacional
population_index = {}

for municipality in population:

    code = municipality["ibge_code"]

    population_index[code] = municipality

# Criar base integrada
integrated_base = []

for municipality in localities:

    code = municipality["ibge_code"]

    population_record = population_index[code]

    integrated_record = municipality.copy()

    integrated_record["population"] = int(
        population_record["population"]
    )

    integrated_record["population_reference_year"] = int(
        population_record["reference_year"]
    )

    integrated_base.append(integrated_record)

# Calcular população total integrada
total_population = sum(
    municipality["population"]
    for municipality in integrated_base
)

# Validar preservação dos registros e da população
original_population = sum(
    int(municipality["population"])
    for municipality in population
)

if (
    len(integrated_base) != len(localities)
    or total_population != original_population
):
    raise ValueError("Inconsistência na base integrada.")

# Salvar base integrada
integrated_path = "data/processed/ibge_integrated.csv"

with open(
    integrated_path,
    "w",
    encoding="utf-8-sig",
    newline=""
) as file:

    writer = csv.DictWriter(
        file,
        fieldnames=integrated_base[0].keys()
    )

    writer.writeheader()
    writer.writerows(integrated_base)

# Exibir resultados
print("\n--- RESUMO DA INTEGRAÇÃO ---")
print(f"Registros integrados: {len(integrated_base)}")
print(f"Quantidade de campos: {len(integrated_base[0])}")
print(f"População total: {total_population:,}")

print("\n--- AMOSTRA DA BASE INTEGRADA ---")

for municipality in integrated_base[:3]:
    print(municipality)

print("\n--- ARMAZENAMENTO ---")
print(f"Base integrada salva: {integrated_path}")
print("Integração concluída com sucesso!")