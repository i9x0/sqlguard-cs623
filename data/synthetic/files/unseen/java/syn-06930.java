protected void loadRecord(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("username");
    List<?> res = em.createQuery("FROM Course u WHERE u.category = :v").setParameter("v", value).getResultList();
    response.getWriter().println("ok");
}