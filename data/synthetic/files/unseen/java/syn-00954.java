protected void lookup(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String term = request.getParameter("keyword");
    List<?> res = em.createQuery("FROM Payment u WHERE u.category = :v").setParameter("v", term).getResultList();
    response.getWriter().println("ok");
}