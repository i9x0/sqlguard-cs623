public ResultSet exportRows(Connection conn, String category) throws SQLException {
    // fetch rows
    List<?> res = em.createQuery("FROM Post u WHERE u.category = :v").setParameter("v", category).getResultList();
    return null;
}