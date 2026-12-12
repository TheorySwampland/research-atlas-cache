# 有限逆质量迹的长度截断

固定[投影稿 (1)](projection.md)的实际切线 $X$。采用该处所列的候选上游，另用 02 [单条有理式](../../../20261211-ising-c4-02-entropy/balance/rational.md)、[换轴向量式 (3)](../../../20261211-ising-c4-02-entropy/balance/vector.md)、[双动量稿 (3)](../../../20261211-ising-c4-02-entropy/infinite/kernel.md)。内积对第二槽线性。写
$$
        Z=-J_\ell1/2,\quad B=\|Z\|^2=\pi\mathcal B_X/6<\infty,
        \qquad \mathcal B_X=\int_0^\infty r^4 b_X(r)\,dr .
$$
$B$ 表整份逆质量迹的平方范数。02 的单条量记为 $B_X(q)=\Re\langle Z,\nu(q)Z\rangle$。$D$ 是单个真实剪切偏振的谱。$\Lambda=\sqrt{\mu(x^2)}$，$\nu(q)=I-\mu(e^{iqx})$。

## 两个公式

对 $R,p,l>0$ 及 $\sigma=\pm1$ 令
$$
 \begin{aligned}
       F_p(s)&=p e^{-ps},\qquad s>0,\\
       T^\sigma_R f&= Z\int f(s)ds
              -J_t\int f(s)\cos(Ms/R)\,ds
              +\sigma J_w\int f(s)\sin(Ms/R)\,ds,\\
       L&=R\Lambda,\qquad P_l=\mathbf1_{L\le l},\qquad
       \xi_p^\sigma=T^\sigma_R F_p=Z_{\sigma Rp},\\
       A_p^\sigma(l)&=P_l T^\sigma_R(\mathbf1_{s>l}F_p).
 \end{aligned}
$$
$A$ 记录输入长度大于 $l$ 的部分在真实长度 $L\le l$ 处的像。实参数 $R$ 在 $A,L,\xi$ 上省略。令
$$
     \Delta_{\sigma\sigma'}(p,r;R)
        =\int_0^\infty 2l\langle A_p^\sigma(l),A_r^{\sigma'}(l)\rangle dl ,
             \qquad Q_X(p,r)=\langle Z_p,\nu(-r)Z\rangle .
$$
这里 $Q_X$ 取 02 双动量稿的次序。实结构与横反射给实配对，以及 $\Delta_{++}=\Delta_{--}$、$\Delta_{+-}=\Delta_{-+}$。有
$$
 \boxed{\begin{aligned}
      \Delta_{++}(p,p;R)&=\frac B{2p^2},\\
      \Delta_{++}(p,r;R)&=
       \frac{2}{(p+r)^2}\left[B-\frac{(p-r)^2}{r^2} Q_X(Rp,Rr)\right],\\
      \Delta_{+-}(p,p;R)&=\frac B{2p^2}-R^2\mathcal G_X(Rp) .
 \end{aligned}}                                                     \tag{1}
$$
末式用 06 [奇部单调量 (1)](../../../20261211-c4-06-exterior-response/pencil/monotonicity.md)，特别
$0\le q^2\mathcal G_X(q)\le B$。还可将这些向量按 $2l\,dl$ 作强积分，得到
$$
 \boxed{\quad
      \int_0^\infty 2l A_p^\sigma(l)\,dl
        =\frac{2}{p^2}\mathscr R(\sigma Rp)\,\mu(e^{i\sigma Rp x}) Z .
       \quad}                                                       \tag{2}
$$
(1)–(2) 不要求无原子。[下一页](limit.md)在无原子条件下用 (2) 确定 (1) 同号核的紫外极限。

## 长度支撑和截断

首先，支在 $[0,l]$ 的分片光滑 $f$ 给
$$
                         P_lT_R^\sigma f=T_R^\sigma f .             \tag{3}
$$
正弦项是 02 [正弦支撑](../../../20261211-ising-c4-02-entropy/balance/zero.md#质量波及边界项)。余弦项在 $L>l$ 上恰为 $Z\int f$。确实按该稿 (1)，可取该区间内紧支、偶延拓光滑、长度积分归一的余弦窗定义 $Z$，减去后是长度积分为零的余弦窗。它的三半阶原像由从零到 $s$ 的积分除以 $s$ 再减原函数，仍支在 $s\le l$。分片截断可用长度稍加宽的光滑逼近，保持一次范数及总变差有界，质量端由 $C\min(1,R/M)$ 和 $D([0,m])\le Cm$ 传递，最后缩回支撑。此处 $Z$ 的定义在 $L=0$ 上无碍。

写 $m=M/R$，$v_q=Z-Z_q$。令 $C_p^\sigma(l)=T^\sigma_R(\mathbf1_{s>l}F_p)$。其 $Z$ 分量为 $e^{-pl}Z$，两剪切的实系数由 $p e^{-(p+im)l}/(p+im)$ 取负实部和负虚部乘 $\sigma$ 给出。因此
$$
   \|C_p^\sigma(l)\|^2=e^{-2pl}\|\xi_p^\sigma\|^2,\quad
   (I-P_l)C_p^\sigma(l)=(I-P_l)\xi_p^\sigma,\quad
   A_p^\sigma(l)=C_p^\sigma(l)-(I-P_l)\xi_p^\sigma .
$$
第二式由 (3)。按层积分即有
$$
 \boxed{\quad
    \Delta_{\sigma\sigma'}(p,r;R)
       =\frac{2B}{(p+r)^2}+C_{\sigma\sigma'}(p,r;R)
                              -\langle L\xi_p^\sigma,L\xi_r^{\sigma'}\rangle ,
       \quad}                                                       \tag{4}
$$
其中 $C_{\sigma\sigma'}$ 是以下核按 $D$ 积分的结果，
$$
  c_{++}(p,r;m)=\frac{2}{(p+r)^2}\Re\frac{pr}{(p+im)(r-im)},\qquad
  c_{+-}(p,r;m)=2\Re\frac{pr}{(p+im)(r+im)(p+r+2im)^2}.
$$
其余符号由同时翻转给出。按 $D$ 可先用两份范数作支配。对 $p=r$ 同号，由 02 [单条长度和式 (3) 前](../../../20261211-ising-c4-02-entropy/infinite/fiber.md#两次微分)，$\|L\xi_p^\sigma\|^2=D[1/(2(p^2+m^2))]=C_{++}(p,p;R)$，得 (1) 首式。异号时
$$
 \langle L\xi_p^+,L\xi_p^-\rangle
         =\|L\xi_p^+\|^2-2\|L(\xi_p^+-\xi_p^-)/2\|^2 .
$$
$1/(2(p^2+m^2))-c_{+-}(p,p;m)=m^2(m^4+2m^2p^2+9p^4)/(2(m^2+p^2)^4)$，故有末式。

同号非对角用 02 [双动量稿 (3)](../../../20261211-ising-c4-02-entropy/infinite/kernel.md#以一枚剪切向量测试换轴)逐质量消去。具体令 $\alpha=(p-r)^2/(p+r)^2$，$d_1=(1-r\partial_r)[r^2/(r^2+m^2)]/2,\ d_2=(1-r\partial_r)d_1$，有
$$
 \begin{aligned}
 r^2\langle L\xi_p^+,L\xi_r^+\rangle
      &=2\alpha Q_X(Rp,Rr)\\
      &\quad+D\left[-(1-\alpha)d_1-\frac{2p}{p+r}(d_1+d_2)
                        +2\Re\frac{pr^3}{(p-im)(r+im)^3}\right] .
 \end{aligned}
$$
方括号通分恰为 $r^2 c_{++}$，即得 (1) 第二式。

## 向量矩

对 $q\ne0$ 取 02 的两枚波
$$
   W_q=\frac{q^2}{M^2+q^2}(v_q-2q v'_q),\qquad
   U_q=\frac{q^2}2\Lambda^2 Z_q+W_q
                              =\mathscr R(q)\nu(q)Z .              \tag{5}
$$
$W_{\sigma Rp}$ 的正负行是 $(p/(p\pm i\sigma m))^3$。对 $C_p^\sigma(l)$ 取 $2l\,dl$ 积分，其范数有上述指数上盖，三份系数直接积分给 $2(Z-W_{\sigma Rp})/p^2$。另一项的积分为 $L^2\xi_p^\sigma$，由 $C_p^\sigma$ 的指数尾及谱演算成立。用 (5) 及 $\mathscr R(q) Z=Z$ 即得 (2)。

本页所需的范数是单切线上的 $B<\infty$。对总质量无穷的回归测度没有把 $Z$ 当成普通直积分向量。
