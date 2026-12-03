protected void getInvoice(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameter("city");
    List<?> res = em.createQuery("FROM Employee u WHERE u.phone = :v").setParameter("v", value).getResultList();
    response.getWriter().println("ok");
}