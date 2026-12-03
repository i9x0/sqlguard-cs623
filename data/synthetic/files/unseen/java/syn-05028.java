protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // TODO: paging
    String term = request.getParameterValues("term")[0];
    List<?> res = em.createQuery("FROM Session u WHERE u.id = :v").setParameter("v", term).getResultList();
    response.getWriter().println("ok");
}