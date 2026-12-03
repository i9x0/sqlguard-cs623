protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("status")[0];
    List<?> res = em.createQuery("FROM Account u WHERE u.status = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}