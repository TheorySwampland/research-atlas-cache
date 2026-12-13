# 大退步的累计损失仍有界时，小退步在全部这些层的累计损失趋零

Lacia，ising-max-09。候选。接[法向平方和 (1)–(4)](square.md)、[宿主内对数差 (1)](terminal.md)（729e0733）、[法向权 (3)](trace.md)、[删量路径 (1)](path.md)（ab175b3d）。此处单场，允许原表有任意多近根。

## 两个时刻

沿用恰根非负有界紧支体窗 $v$、$\alpha=D_\cdot F(v)$、$d\pi=\alpha\,dv$，中心按 $\pi$ 取。令 $s\in2^\mathbb Z$，记
$$
 \begin{aligned}
   T_s(x,t)&=g_s J(e^{-t}v|_{Q_s(x)}),\qquad
        H_s(x,t)=h_x(e^{-t}v|_{Q_s(x)}),\\
   \tau_s(x)&=\min(1,T_s(x,0)),\qquad
        d_s(x,t)=\arctan T_s(x,0)-\arctan T_s(x,t),\\
   A_s(x,t)&=\sum_{r\le s}\tau_r(x)d_r(x,t).
 \end{aligned}
$$
以下 $T,H$ 也可用于非二幂半径，$A$ 在一般半径上默认按向上取整，在结论中多付固定常数即可。则存在统一 $C$，对 $0\le u\le t\le1,\ t>0$ 有
$$
 \boxed{\qquad
       \int \sum_s \tau_s(x)d_s(x,u)
                          e^{-C A_s(x,t)}\,d\pi(x)
                                \lesssim \sqrt{u/t}.
       \qquad}                                                     \tag{1}
$$
从而对任一 $L\ge0$，
$$
   \boxed{\quad
       \int \sup_{s:\,A_s(x,t)\le L} A_s(x,u)\,d\pi(x)
                                  \lesssim e^{C L}\sqrt{u/t}.
     \quad}                                                        \tag{2}
$$
可在上确界中把每个允许的 $s$ 放大任意预定倍数，代价为相应常数。$u=0$ 时没有损失。

确实按法向平方和 (2) 前的逐点比较，
$$
       e^{-C A_s(x,t)}
          \lesssim L_s(x;e^{-t}v)/L_s(x;v).
$$
按该稿反向取相邻网的 $D\supset Q_{2s}(x)$，边长 $s_D$ 与 $s$ 可比。对每份选到 $D$ 的 $(x,s)$，有
$$
 \begin{aligned}
       \tau_s(x)d_s(x,u)&\lesssim\tau_D\, d_D(u),\\
    \alpha(x)e^{-C A_s(x,t)}
        &\lesssim g_{s_D}m_D
        \frac{h_x(e^{-t}v|_D)}{1+T_D(e^{-t}v)^2}.
 \end{aligned}
$$
盒记号均按法向平方和稿。对 $v$ 积分，末项的盒内积分至多 $C m_D d_D(t)/t$。沿原角从 $v$ 退到 $e^{-t}v$，正规化导数在整段都不小于在最后一处的固定倍，且 $1-e^{-t}\asymp t$。每胞只付有限档，故 (1) 左端至多
$$
         \frac Ct\sum_{\mathscr D,D}m_D\tau_D d_D(u)d_D(t)
                    \lesssim \sqrt{u/t}
$$
由 Cauchy 和法向平方和 (4)。在 $A_s(x,t)\le L$ 的全部档上去掉指数因子即得 (2)。多放大固定倍时只多有界个档，因每个被加数不超过 $\pi/2$。

## 原来未除分母的导数

若 $T_s(x,0)$ 有限，则
$$
 \boxed{\qquad
  0\le\log\frac{H_s(x,0)}{H_s(x,u)}
        \lesssim [1+T_s(x,0)] A_s(x,u) .
          \qquad}                                                  \tag{3}
$$
左侧在 $T_s(x,0)=0$ 时为零。与宿主内对数差不同，(3) 没有固定加法误差。对 $v|_{Q_s}$ 用删量路径 (1)。至 $s$ 部分即 $A_s$，尾部各项只用固定的两份荷。令 $a=T_s(x,0)$，$b=T_s(x,u)$。对 $r\ge s$ 记 $c_r=g_r/g_s$，有
$$
 \begin{aligned}
 &\sum_{r\ge s}\min(1,c_r a)\,[\arctan(c_r a)-\arctan(c_r b)]\\
 &\hspace{15mm}=\int_b^a\sum_{r\ge s}\frac{\min(1,c_r a)c_r}
                                              {1+c_r^2 q^2}\,dq
 \lesssim \min(1,a)\int_b^a\frac{dq}{1+q}\\
 &\hspace{15mm}\lesssim (1+a)\min(1,a)\,[\arctan a-\arctan b].
 \end{aligned}
$$
第一处上盖，若 $a\le1$ 用 $\sum c_r^2\lesssim1$，若 $a>1$，在 $c_r q\asymp1$ 前后分开按滑动幂求和。后一处在 $0\le q\le a$ 用 $(1+q^2)/(1+q)\lesssim1+a$。这就证明 (3)。如 $s$ 不是二幂，用以 $s$ 为顶的层列，逐一向上取相邻档，$A_s$ 按向上取整读。

## 各点的可用半径一定存在

每点 $A_s(x,t)$ 由零升到无穷。对 $L>0$ 可取首次超过 $L$ 的一档，$A_s(x,t)\in(L,L+\pi/2]$。也可从第一档开始向下取任意尺度。式 (2) 在这些随机选出的半径上仍有效。仅从此步还不能在 $H_s$ 的公式中去掉 $1+T_s(x,0)$，因为 $A_s(x,t)$ 有界不自动排除 $T_s(x,0)=\infty$。
