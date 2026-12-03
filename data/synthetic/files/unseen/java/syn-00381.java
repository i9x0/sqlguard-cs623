protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("keyword")[0];
    List<?> res = em.createQuery("FROM User u WHERE u.category = :v").setParameter("v", term).getResultList();
    response.getWriter().println("ok");
}