public ResultSet loadRecord(Connection conn, String search) throws SQLException {
    List<?> res = em.createQuery("FROM Post u WHERE u.status = :v").setParameter("v", search).getResultList();
    return null;
}