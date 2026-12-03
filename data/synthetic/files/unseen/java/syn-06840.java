public ResultSet exportRows(Connection conn, String item) throws SQLException {
    List<?> res = em.createQuery("FROM Ticket u WHERE u.email = :v").setParameter("v", item).getResultList();
    return null;
}