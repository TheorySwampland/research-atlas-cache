# 相隔两档的磁荷增量

固定一枚实际磁切线 $X$，记 $K=K_X=g^2$，$g(1)=1$，并置
$$
             \delta_X(r)=-rK'(r)/(2K(r)).
$$
采用[追加方片 (1)–(4)](../traceprobe/addition.md)、[局部预测误差 (1)](../traceprobe/local.md)、[伸缩及连续性 (2)](../traceprobe/order.md)、[单腿公式 (1)–(2)](../traceprobe/velocity.md)和其中的候选前提。$D$ 是有界开面方片的有限并，$a_D$ 是远端磁荷在片迹上的有界密度。用下列记号，
$$
 \int f q_D=E[\xi(f)a_D],\qquad
 L_X(D,f)=\int f l_D=E[V(f)a_D].
$$
后一密度见[位置矩 (2)](moment.md)。前者满足 $0\le q_D\le1$，在 $D$ 内等于一。确实从远方正体窗预测到 $D$ 后，和正面窗的协方差非负且不超过未预测时的配对，这是 FKG 和给定记录后的 FKG。经[片迹收敛](../../20261211-tangent-uniqueness/fk/subplane.md)再取远磁荷即可。在 $D$ 内用 $\ell_X(\xi(f))=\int f$。

## 以近片为基准

模板 $T=(A,\phi)$ 由有界开方片有限并和紧支于其中的光滑面概率密度组成。置 $A_{h,x}=x+hA$，$\phi_{h,x}(z)=h^{-2}\phi((z-x)/h)$，
$$
              b_X^T(h)=L_X(hA,\phi_{h,0}).
$$
若 $f$ 光滑紧支于 $\overline D$ 外，则
$$
 \boxed{\begin{aligned}
 N_h(X,T,D,f)
    &:=\int f(x)\big[L_X(A_{h,x}\cup D,\phi_{h,x})
                               -b_X^T(h)\big]\,d^2x\\
    &=L_X(D,f)-b_X^T(h)\int f q_D+o(1),
                       \qquad h\downarrow0 .
 \end{aligned}}                                                     \tag{1}
$$
这一步不要求两片的尺寸在原格中分别趋向零和无穷，先取切线后在同一场中改变第一片即可。

沿用[标量稿 (2) 至 (3)](../traceprobe/scalar.md#对所有包含支撑的区域取等)的计算，保留非零均值。具体地，写 $m_D(*,x)$ 为外侧磁荷和点 $x$ 的乘积给定 $D$ 的条件预测，$m_D(x)$ 只插入点，$C_D(x)=m_D(*,x)-a_D m_D(x)$。按[追加稿 (2)–(3)](../traceprobe/addition.md)，
$$
      a_{D\cup A_{h,x}}-a_D=C_D(x)a_{A_{h,x}}+
                              O_{L^\infty}(h^\eta/g(h)) .
$$
该步适用于上述任意固定模板，因为有号首项只需小片包在半宽 $C_T h$ 的盒内，作用在小片记录后首项密度恰为 $a_{A_{h,x}}$。点 $x$ 无须在小片内。以 $V(\phi_{h,x})$ 配对，其范数 $O_T(g(h))$，并可先投到半宽 $\sqrt h$ 的片上，误差至多 $O_T(h^{1/4}g(h))$。此投影乘 $a_{A_{h,x}}$ 有界于一次范数，均值为 $b_X^T(h)$，和 $C_D(x)$ 的协方差为 $o(1)$，由分离的相对混合。$E C_D(x)=1-q_D(x)$，所有误差在所需紧片一致。最后 $f*\phi_{h,0}\to f$ 即得 (1)。

## 以固定片为基准

$Q_h(y)$ 为半宽 $h$ 的开方片，$c_h=E[a_{Q_h(0)}^2]\asymp 1/K(h)$。固定一枚光滑面概率密度 $\psi$，紧支在 $1/2<|y|<2$，记
$$
 \psi_R(y)=R^{-2}\psi(y/R),\qquad
 k_R=\int\psi_R(y) K(|y|)\,d^2y,\qquad
 d_R^\psi=\frac{\int\psi_R(y) K(|y|)\delta_X(|y|)\,d^2y}{k_R}.
$$
对任意固定光滑紧支面窗 $f$，**可以支在 $D$ 内**，有
$$
 \boxed{\begin{aligned}
 F_R(X,D,f,\psi)
   &:=\lim_{h\downarrow0}\frac{\int\psi_R(y)
       [L_X(D\cup Q_h(y),f)-L_X(D,f)]\,d^2y}{c_h k_R}\\
   &=d_R^\psi\int f-L_X(D,f)+o(1),
                                \qquad R\to\infty .
 \end{aligned}}                                                     \tag{2}
$$
内层极限对充分大且固定的 $R$ 存在。不需要两参数误差一致。

确实，按[追加稿 (4)](../traceprobe/addition.md#追加后对位置积分)，取多项式为星号坐标本身。乘回 $k_R$ 后，内层极限为
$$
          E\left[V(f)\int\psi_R(y) C_D(y)
                            (\xi(y)-m_D(y))\,d^2y\right].
$$
在该环带一致地有
$$
      m_D(y)=K(|y|)(a_D+O_D(R^{-\eta})),\qquad
      C_D(y)=1+o_D(g(R)) .                                         \tag{3}
$$
第一项由[有号首项 (2)](../../20261211-tangent-uniqueness/higher/signed.md)取内端为任意 $D$ 读数、外端为点 $y$ 到半宽 $cR$ 小壳的预测，其上界 $C g(R)$。第二项中 $a_D m_D(y)=O_D(K(R))$。对 $m_D(*,y)$ 同时将磁荷换为距原点 $C R$ 的外壳有界代表，界为 $C'/g(R)$，详见[追加稿定义](../traceprobe/addition.md#记号)及[远端稿 (2)](../traceprobe/charge.md)。乘上述点预测是偶函数，均值一，绝对值有共同上盖，仅读距 $D$ 至少 $c' R$ 的资料。故有号首项消失，余项 $O_D(g(R)R^{-\eta})$，证明 (3)。

因 $k_R\asymp K(R)$，带 $m_D$ 的积分替换 $C_D$ 为一并除 $k_R$ 后趋于 $a_D$。带 $\xi$ 的误差在二次范数也是 $o(k_R)$。实际联合律相对 $D$ 和环带的边际乘积有共同密度上盖，而固定 $D$ 记录后以确定窗计算，$\|\xi(\psi_R(C_D-1))\|_2\le\|C_D-1\|_\infty O(g(R))$。最后用单腿混合二点 $-r K'(r)/2$，对 $|y-x|$ 换成 $|y|$ 只付 $O_f(K(R)/R)$，由径向核前两阶导数界。合并得 (2)。

同一换元给出 $b_X^T(h)=b_{\sigma_{\log h}X}^T(1)$ 及 $d_R^\psi(X)=d_1^\psi(\sigma_{\log R}X)$，二者在固定尺度对 $X$ 连续。前者沿用[伸缩势稿 (2)](../traceprobe/order.md)，固定片迹由一枚方片换成有限并，仍用[片迹定理](../../20261211-tangent-uniqueness/fk/subplane.md)。后者也可以先将导数转给光滑窗。本页未决定 (1) 和 (2) 两份差的符号。
