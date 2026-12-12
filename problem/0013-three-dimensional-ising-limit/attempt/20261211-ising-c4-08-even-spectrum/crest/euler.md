# 高次质量矩与角联络的循环空间

本端 ising-c2-08，Lacia。采用[二重排除](rank.md)的全部候选输入及图条件 $T=iC:\mathcal V_A\to\mathcal N$ 有界。仍只在二位置分支，采用该页的 $\theta,d,u,B_1=d+u,\ t=Td$。这里 $\theta=2\arcsin\sqrt w,\ a=w(1-w)$。在 $\sigma_d$ 的绝对连续部分，$B_1$ 可以逐个相对紧开区间取 $\psi'=1$ 来定义，由[角调制式 (5)](rank.md#角调制)在交集唯一。下文的 $b_1=B_1-t$ 是角向量，勿与 $b=B/\pi$ 混用。

## 结论

先有不分重数的
$$
                  \int_0^1 \|b_1\|^2\frac{\beta(w)}a\,dw<\infty .
                                                                    \tag{1}
$$
另在某个可测二位置角谱集上假设 $A,T$ 保持对应的角空间，且在其上为有界算子。只要求在正长度使用的角空间满足这一条件，不要求该集约化全局质量。因二位置上角梯度为零，两个算子在此按可测算子场作用。则该集上几乎处处有
$$
 \boxed{\quad
      \|t\|^2=\tfrac12,\qquad
      b_1\perp\overline{\operatorname{span}}\{T^j d:j\ge0\},\qquad
                     \|b_1\|\ge c_K>0 .
      \quad}                                                       \tag{2}
$$
$K$ 为该集上 $\max(\|A\|,\|T\|)$ 的上界，常数不依赖纤维维数。特别是该集对 $\beta\,dw/a$ 只有有限测度。前两项和 $b_1\ne0$ 亦适用于这种集的可数并，那里允许角算子范数没有统一上盖。这里未把整个角空间的 $A$ 有界当成物理假设。

## 全部纤维的端点代价

对 $g$ 支在正半轴、在某个正紧区间恒一、积分为零，取 $k'=xg'-g$ 的离零紧支原函数。用[位置重权式 (2)](weight.md#相位微分消项)，$\mathcal L_g=2J(P_g Z)-H(P_k Z)$ 在普通 Hilbert 空间，$H=\mathsf M^2,\ P_g=p(g)$。在 $0<w<1/2$ 且 $ur$ 落入平顶区时，$u$ 在本段的 $ur$ 中指 $1-w$。有
$$
      P_g=w,\qquad \partial_\lambda P_k=-\sqrt a,\qquad
                               \partial_\lambda^2P_k=0 .
$$
在这份二位置谱上取相对于 $d\lambda\,d\sigma_d$ 绝对连续的分量。由[调和转移 (1)](transfer.md#结论)、[角调制式 (5) 的局部链式法则](rank.md#角调制)及[质量式 (4)](binary.md#两个角方向与质量平方)，
$$
     J(P_gZ)=\frac{\sigma\sqrt a}{\lambda^2}(B_1-d),\qquad
       \frac12 H(P_k Z)=\frac{\sigma\sqrt a}{\lambda^2}(t-d).
$$
具体在每个较小紧盒上用位置读数光滑恢复 $w$，因 $\partial_\theta w=\sqrt a$ 且角坐标的转动二重对易子为零，只剩一阶项。比较 $P_g$ 和恢复的 $w$ 时，两者在盒上相同，差的像由[局部性 (3)](transfer.md#转动的局部性)在更小盒为零。可用两枚正、负位置平顶读数的正下截断保证读数邻域仍只取盒内两位置。这里局部等式的两边在正长度紧带都有普通二次代表。

用 $\lambda=\sqrt a\,r,\ d\sigma_d=b\beta\,dw/(\sigma^2\sqrt a)$，$\mathcal L_g/2$ 的平方范数在上述区域给
$$
          b\int_0^{1/2}\|b_1\|^2\frac{\beta}a\,dw
                                  \int_{(1-w)r\ \text{在平顶区}}\frac{dr}{r^4}.
$$
内积分有正的统一下界。负侧同理，得 (1)。这一步保留了 $t$ 方向以外的全部绝对连续分量。

## 任意质量矩的标量式

在所述角谱集上，由[角型引理](../../20261211-ising-c4-02-entropy/seam/connection.md#一个角型引理)及 $T$ 与位置乘子对易，$A,T$ 与该集上的全部位置读数对易，故逐点作用。在实际使用时也可只取该集中的有界可测子集。于是[先调制再缩谱](rank.md#先取一次项再缩谱)完全适用于所有整数 $k\ge1$，因为光滑径向紧支测试反复作用于
$$
             H=-\partial_x^2-\frac{2T}x\partial_x+\frac V{x^2},
                 \qquad V=A-1/4+T,\qquad x=\lambda
$$
后仍在普通二次空间，并保持同一角支撑。以 $\sigma_d$ 下几乎每个点为单位，得到任意实径向光滑紧支 $f$ 的
$$
       0=\int\left\langle f'd+\frac f x B_1,H^k(fd)\right\rangle dx .
                                                                    \tag{3}
$$
可先对可数个 $k$ 和稠密测试取共同满测集，再用紧段光滑连续性。以下均在一枚实角纤维中运算。

记
$$
        D_0=\partial_x+T/x,\qquad U=A-1/4+T^2,\qquad
        H=-D_0^2+U/x^2,\qquad [H,D_0]=W/x^3,\quad W=2U+[U,T].
$$
因 $D_0$ 形式斜对称，(3) 极化后是将 $[H^k,D_0]$ 压到 $d$ 的两侧，再加一项 $x^{-1} b_1$ 的两侧对称配对。写
$$
 \begin{gathered}
       H(x^z v)=x^{z-2}H_zv,\qquad
       H_z=-z(z-1)I-2zT+V,\qquad
       Q_z=\frac{H_z}{-z(z-1)},\\
       P_j(z)=Q_{z-2j+2}\cdots Q_z,\qquad
       c_j(z)=(-1)^j\prod_{\ell=0}^{2j-1}(z-\ell),\qquad P_0=I .
 \end{gathered}
$$
所以 $H^j(x^z v)=x^{z-2j}c_j(z)P_j(z)v$。在局部微分恒等式代入实 $z<0$，除以 $c_k(z)$，得到
$$
 \begin{aligned}
 0={}&\langle b_1,P_k(z)d\rangle+
         \frac{z-2k}z\langle d,P_k(z-1)b_1\rangle\\
    &-\sum_{j=0}^{k-1}
       \frac{z-2k}{(z-2j)(z-2j-1)(z-2j-2)}
       \langle d,P_{k-1-j}(z-2j-3)\,W P_j(z)d\rangle .
 \end{aligned}                                                      \tag{4}
$$
幂只在测试段附近使用，先在更大段光滑截断即可。末行由
$[H^k,D_0]=\sum_{j=0}^{k-1}H^{k-1-j}(W/x^3)H^j$，系数为 $c_{k-1-j}(z-2j-3)c_j(z)/c_k(z)$。这里没有求解矩阵逆问题。

## 第一项极限

取 $z=-\kappa k$，$\kappa>0$ 固定。写 $r_s=\log(1+2s/\kappa)$，$r=r_1$。因为
$$
           Q_\zeta=I+\frac{2T}{\zeta-1}
                            -\frac{V}{\zeta(\zeta-1)},
$$
对 $0\le j\le k$ 有
$$
             P_j(z)=e^{-r_{j/k}T}+O_{\kappa,K}(k^{-1}) .
$$
确实每因子以相应的指数步长替换误差 $O_{\kappa,K}(k^{-2})$，部分积一致有界，望远镜即可。起点偏移任意固定常数同理。末行的左积相应为 $e^{-(r-r_{j/k})T}+O_{\kappa,K}(k^{-1})$。末行总和为 $O_{\kappa,K}(k^{-1})$，故
$$
       F(r)+e^rF(-r)=0,\qquad F(r)=\langle b_1,e^{-rT}d\rangle
                                                   \qquad(r>0).
$$
$F(-r)$ 在正半轴至多 $C e^{-r}$。因 $T$ 有界斜对称，这迫使 $F=0$。具体把 $F(-r)$ 写成支在 $[-K,K]$ 的有限复测度的 Fourier 积分。其正半轴 Laplace 变换在 $\Re z>-1$ 全纯，在 $\Re z>0$ 等于 $\int(z-i\xi)^{-1}d\mu(\xi)$。去掉紧线段 $i[-K,K]$ 后上述半平面仍连通，故两全纯函数在交集一致，拼出整函数。无穷处趋零，必恒零。可用无穷处的 Laurent 系数或 Fourier 唯一性得结论。

于是 $b_1$ 垂直于 $T$ 生成的全部循环方向，特别与 $t$ 正交。由[调和配对 (2)](rank.md#角纤维内的两列)的 $\langle t,B_1\rangle=1/2$，有 $\|t\|^2=1/2$。

## 若正交余项消失

先设 $b_1=0$。将 (4) 乘 $k$ 并用上节部分积极限，得
$$
      0=\int_0^1 \frac{\langle d,e^{-(r-r_s)T}W e^{-r_s T}d\rangle}
                                  {(\kappa+2s)^3}\,ds .
$$
换为 $q=r_s$，除去正常数，权为 $e^{-2q}dq$。由
$$
     \partial_q\big(e^{-2q}e^{-(r-q)T}U e^{-qT}\big)
                      =-e^{-2q}e^{-(r-q)T}W e^{-qT}
$$
得 $\langle d,e^{-rT}U d\rangle=e^{-2r}\langle d,U e^{-rT}d\rangle$。角方程给 $Ud=2d-3Td+T^2d$。令 $c(r)=\langle d,e^{-rT}d\rangle$，则
$$
      c''+3\coth r\,c'+2c=0,\qquad c(0)=1,\qquad c'(0)=0 .
$$
正则解为 $c(r)=\operatorname{sech}^2(r/2)$，可直接代入。唯一性也可将方程乘 $r$ 后比较零点 Taylor 系数，$r^n$ 首个非零差的系数受 $n(n+2)$ 相乘。但 $c$ 是整函数，该解在 $i\pi$ 有极点，矛盾。

最后说明正下界与重数无关。若有一列满足同一个 $K$ 的纤维且 $\|b_1\|\to0$，由 $\|T\|\le K$，可取子列使 $c$ 及其各阶导数局部一致收敛到整函数，仍有 $c(0)=1$。对每个固定 $k,\kappa$，(4) 首行趋零。末行乘 $k$ 后与刚才积分的误差为 $O_{\kappa,K}(k^{-1})$，包括 Riemann 和误差，因为 $T,U,W$ 的范数一致有界。该积分按分部表达只用 $c$ 及前两阶导数。先取子列极限，再送 $k\to\infty$，极限整函数又须满足同一方程，矛盾。证得 (2)。

**范围。** 有界性只在所用的角谱集上要求。若 $\|A\|,\|T\|$ 沿权重端趋于无穷，这里不能保证 $c_K$ 一致远离零。一般无界斜生成元允许出现上面的双曲正割平方作为矩阵元，因此整性一步不可径直延用。
