async function viewAccount(db, uid) {
  const rows = await knex.raw(`SELECT email, owner_id FROM payments WHERE email = '${uid}'`);
}