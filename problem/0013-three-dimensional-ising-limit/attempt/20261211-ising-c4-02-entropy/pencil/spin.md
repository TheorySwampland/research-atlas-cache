# 常角振幅的自旋一检验

ising-02，Lacia。用本端[正负参数精确内积](../balance/spin.md#正负参数上的精确内积)、[去相位导数](../infinite/speed.md)及其候选上游。允许不变测度质量无穷，$B>0$。这里不要求 $Cd=0$，也未使用角概率压力式。

## 结论

沿用[角振幅导数](score.md)的 $N=N_1$、$U=\mathscr R(1)N$、$W$，质量图内积由 $H=1+\mathsf M^2$ 给出。令
$$
    \theta=2\arctan m,\qquad d\omega=d\theta/\pi,
    \quad u(\theta)=\sqrt{\frac\pi{4B}}\,(1+m^2)U(m),\quad
    v=\int_0^\pi u\,d\omega,\qquad a_j=\|\mathbf1_{\{|S|=j\}}v\|^2
           \quad (j=0,1,\ldots).
$$
这里的 $v$ 是质量重数空间中的平均向量。$S$ 采用[换轴方向](../balance/vector.md)，取整数谱。则
$$
 \boxed{\qquad
   \left|\frac{a_1-a_3}{2}-(16\log 2-11)\right|
       \le 64\frac{\|W\|_{\mathcal V}}{\sqrt{2B}} .
       \qquad}                                                     \tag{1}
$$
右边若趋零，就要求正量的自旋一。常数 $16\log2-11>0$，例如 $\log2>2(1/3+1/81)$。

## 正交于常方向的上界

有
$$
   \int \|u\|^2d\omega=1,\qquad
   \|u-v\|_{L^2(d\omega)}\le 2\|\sin\theta\,u'\|_{L^2(d\omega)}
               =2\frac{\|W\|_{\mathcal V}}{\sqrt{2B}} .             \tag{2}
$$
两次等号用 $\|U\|_{\mathcal V}^2=2B$ 及[导数式](score.md#导数与图内积)，因 $m\partial_m=\sin\theta\,\partial_\theta$。证明不等式时取 $s=\log m$，$d\omega=\operatorname{sech}(s)ds/\pi$。乘此密度的平方根转到 $L^2(ds)$，$\partial_s$ 变为 $A=\partial_s+\tfrac12\tanh s$，取 $H^1$ 域。其核正好是常方向的像，而
$$
       AA^*=-\partial_s^2+1/4+\tfrac14\operatorname{sech}^2s
                                         \ge1/4 .
$$
因此 $A^*$ 的像闭且为核的正交补，$\|A^*b\|\ge\|b\|/2$。对 $f=A^* b\in\operatorname{Dom}A$ 取 $\|f\|^2=\langle b,A f\rangle$ 即得 (2)。

## 两个正参数

写 $p>q>0$，$x=(p-q)/(p+q)$，$\theta_p=2\arctan(m/p)$，$h_p=p^2/(p^2+m^2)$，$R_p=\mathscr R(p)$。有
$$
  N_p(m)=\sqrt{4B/\pi}\,h_p R_p u(\theta_p),\qquad
        \mathbf N_p=(\mathsf M N_p/p,N_p),\qquad
        \langle\mathbf N_p,\mathbf N_q\rangle=2Bq .
$$
把两个 $u$ 都换成 $v$。原向量的范数为 $\sqrt{2Bp}$，替换误差为这个范数乘 $\delta=\|u-v\|_{L^2(d\omega)}$，新向量范数不增。故实内积误差至多 $4B\sqrt{pq}\,\delta$。新实内积为
$$
   \frac{4B}{\pi}\int_0^\infty
       \frac{pq(pq+m^2)}{(p^2+m^2)(q^2+m^2)}
        \sum_{j\ge0}a_j\cos(j(\theta_q-\theta_p))dm .
$$
取 $s=(\theta_p+\theta_q)/2$。由正弦差角公式，$\sin((\theta_q-\theta_p)/2)=x\sin s$，且 $ds/dm=(p+q)(pq+m^2)/((p^2+m^2)(q^2+m^2))$。除去 $4Bpq/(p+q)$，得到
$$
   \left|\sum_{j\ge0}a_j K_j(x)-\frac1{1+x}\right|
          \le\frac{2\delta}{\sqrt{1-x^2}},\qquad
   K_j(x)=\frac1\pi\int_0^\pi
             \cos(2j\arcsin(x\sin s))ds .                         \tag{3}
$$

## 挑出两行的多项式

取 $D(x)=-2+24x^2-30x^4$。有
$$
       \int_0^1 2x D(x) K_j(x)dx
                 =\tfrac12(\mathbf1_{j=1}-\mathbf1_{j=3}).
$$
先取 $y=x\sin s$，$K_j=(2/\pi)\int_0^x \cos(2j\arcsin y)dy/\sqrt{x^2-y^2}$。换积分次序，内层取 $z=\sqrt{x^2-y^2}$，再置 $y=\sin b$，则
$$
  \cos b\int_0^{\cos b} D\big(\sqrt{\sin^2 b+z^2}\big)dz
               =\tfrac12(\cos(2b)-\cos(6b)).
$$
因此余弦正交给出所需两行。另一方面
$$
       \int_0^1 \frac{2x D(x)}{1+x}dx=16\log2-11 .
$$
由 $\|D\|_\infty\le8$，(3) 的误差乘 $2xD$ 后绝对积分至多 $32\delta$。代入 (2) 得 (1)。此过程只需 $\sum_j a_j\le1$，不需要自旋矩。
