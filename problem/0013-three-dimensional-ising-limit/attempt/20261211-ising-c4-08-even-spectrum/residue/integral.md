# 非固定回归上全向量差的小幂

本端 ising-c2-08，Lacia。采用[一条轨道检出固定点](uniform.md)及其中三维临界 Ising 的上游。增用 02 [高能壳 (1)–(2)](../../20261211-ising-c4-02-entropy/isolate/improve.md)、[闭扇区 (1)–(3)](../../20261211-ising-c4-02-entropy/isolate/sector.md)、[有限表包络](../../20261211-ising-c4-02-entropy/glide/average.md#有限表控制)，均保留其候选前提。这里把零向迹预解式送回**实热时的全重数波**。在[首次和末次访问](../screen/excursion.md#首次与末次访问)选出的一条非固定轨道上也可积。

## 全向量上盖

实热时 $t>0$，正倍率 $\alpha>1$，记
$$
 \begin{aligned}
    G_X(t)&=g_t-\delta_X(1)v_t,\qquad
                 g_t=tH v_t+(4t)^{-1}h v_t,\\
    V_X(t,\alpha t)&=G_X(\alpha t)-e^{-(\alpha-1)tH}G_X(t),\\
    L_X(z)&=\frac{z^6\|(H+z)^{-2} B'_z\|^2}{n_X(2/z)}
                                        \qquad(z>0).
 \end{aligned}
$$
这里 $B'_z$ 用普通导数，$n_X(2t)=\|v_t\|^2$，$\delta_X(z)$ 为[一阶响应的标量归一](response.md#标量归一)，$L_X$ 在本页只指上式。固定 $\epsilon>0$ 任意小，$j\ge0$ 任意整数。令 $\Omega_X$ 为 02 闭扇区稿采用的[小壳预测包络](../../20261211-ising-c4-02-entropy/isolate/ward.md#结论)，其中的指数充分小，有
$$
 \boxed{\begin{aligned}
   \|(1+H)^{1/2}(t\partial_t)^j G_X(t)\|
       +\|(1+H)^{1/2}(t\partial_t)^j V_X(t,\alpha t)\|
          &\le C\Omega_X^{1/2-\epsilon},\\
   \|(1+H)^{1/2}(z\partial_z)^j((H+z)^{-2} B'_z)\|
          &\le C\Omega_X^{1-\epsilon}.
 \end{aligned}}                                                       \tag{1}
$$
常数可在 $t,z$ 的正紧段和 $\alpha$ 的 $(1,\infty)$ 内紧段一致取得。第一行只付迹包络的接近半次幂，平方仍可用于 02 的无穷总质量测度。

## 由预解式到实热时

令 $d=\delta_X(1)$，$\mathsf x=J1$。按[一阶响应 (1)](response.md#首项的双积分)有
$$
       W_d(z)=(H+z)^{-2}(B_z-d\mathsf x)
             =\int_0^\infty e^{-zt}\,t G_X(t)\,dt,\qquad \Re z>0.
                                                                    \tag{2}
$$
先按普通向量读。由 02 闭扇区稿[解析插值](../../20261211-ising-c4-02-entropy/isolate/sector.md#迹余项的解析插值)，$|\arg z|\le\theta<\pi$ 时
$$
     \|(1+H)^{1/2}W_d(z)\|
       \le C_{\theta,\eta}(|z|+|z|^{-1})^N
                            \Omega_X^{1-\theta/\pi-\eta}.             \tag{3}
$$
说明全径向的代价。该稿在 $1/2\le|z|\le2$ 上给相应扇区小量，$d$ 与其实校准常数之差为 $O(\Omega_X^{1-\eta})$。对 $Y=\sigma_{-\log |z|/2}X$ 使用这段上盖，按同稿的 $\Omega_Y$ 及校准常数的换元界，代价是 $|z|+|z|^{-1}$ 的固定幂。$\mathsf x$ 的负图也有同类上盖。故 (3) 对全部半径成立，指数中的 $\eta>0$ 可以任意小。若取 $z$ 在正紧段的足够小角邻域，Cauchy 估计适用于全部固定阶导数。用
$$
       (H+z)^{-2}B'_z =W_d'(z)+2(H+z)^{-1}W_d(z)
$$
即得 (1) 的第二行。

固定 $\theta>\pi/2$ 充分近 $\pi/2$。取 $\Gamma$ 从无穷沿辐角 $-\theta$ 到单位圆、沿单位圆经过 $1$ 到辐角 $\theta$、再沿该辐角到无穷。则
$$
       t G_X(t)=\frac1{2\pi i}\int_\Gamma e^{tz}W_d(z)\,dz .
                                                                    \tag{4}
$$
为说明轮廓变形，由 02 [复参数的质量图 (2) 前后](../../20261211-ising-c4-02-entropy/isolate/complex.md#质量图)的普通向量上盖
$$
        \|W_d(z)\|\le C_\theta
            \sum_{\delta=\delta_\pm}|z|^{-2+\delta/2},
           \qquad |\arg z|\le\theta
$$
可在 $\Re z=1$ 对 (2) 用绝对收敛的 Fourier 反演。以大圆弧将竖线两端分别推至上、下射线，弧上 $\Re z\le1$，故弧积分趋零。于是先有普通向量的 (4)。沿 $\Gamma$，用 (3) 和两条射线上的指数快降得质量一阶图中的绝对收敛，且可对 $t$ 作任意固定次微分。取 $\theta/\pi+\eta<1/2+\epsilon$，得到 (1) 的第一行，含半群的项只须在正热时紧段作有界乘子演算。这里没有将接近实轴的整次幂直接搬过一个直角。

## 无穷总质量及单条轨道

设非固定集非空。取 02 [小幂回归 (1)–(2)](../../20261211-ising-c4-02-entropy/infinite/weight.md)的非零不变 Radon 测度 $m_*$（支在非固定部分），及有限表包络给的 $0<r_0<1$。如 $m_*$ 有限，可取任意 $r_0\in(0,1)$。这里及下文
$$
     D_X(t)=\|V_X(t,\alpha t)\|^2/n_X(2t).
$$
固定 $2r_0<p<2,\ r_0<q<1$，则
$$
    \boxed{\quad
       0<\int D_X(1)^{p/2}\,dm_*(X)<\infty,\qquad
       0<\int L_X(1)^{q/2}\,dm_*(X)<\infty .
    \quad}                                                          \tag{5}
$$
两个被积量分别可换成对任意正紧区间的上确界。也可取更大的 $p,q$。证明时先将 $\epsilon$ 取得充分小，使 $p(1/2-\epsilon),q(1-\epsilon)$ 都大于 $r_0$。由 02 有限表包络和闭扇区稿的[不变测度](../../20261211-ising-c4-02-entropy/isolate/sector.md#不变测度下的式子)，$\Omega_X$ 有有界且 $r_0$ 次幂可积的共同可测上盖。用 (1) 即得可积性。对每个非固定 $X$，$D_X(t)$ 与 $L_X(z)$ 的零集各自在正实轴离散，否则由[单切线刚性](rigidity.md)固定。换元满足
$$
       D_{\sigma_s X}(t)=D_X(e^{2s}t),\qquad
       L_{\sigma_s X}(z)=L_X(e^{-2s}z) .
                                                                    \tag{6}
$$
第二式因 $Y=\sigma_s X$ 时 $B_{Y,z}= (e^s K_X(e^s))^{-1/2} B_{X,e^{-2s}z}$，导数另付 $e^{-2s}$，预解平方另付 $e^{-4s}$。用不变性和 Tonelli 对 $0\le s\le1$ 积分，得两个量均在 $m_*$ 几乎处处严格正。

在[单条非固定轨道稿](../screen/excursion.md)的第二种构造中，即排除该稿 (1) 后，还可以要求见证 $X$ 在同一条轨道上满足
$$
 \boxed{\begin{aligned}
   0&<\sum_{j\in\mathbb Z}
                \sup_{2^j\le t\le2^{j+1}} D_X(t)^{p/2}<\infty,\\
   0&<\sum_{j\in\mathbb Z}
                \sup_{2^j\le z\le2^{j+1}} L_X(z)^{q/2}<\infty .
 \end{aligned}}                                                       \tag{7}
$$
确实先在该稿 (6) 中使用 (5) 的紧区间上确界版本。按 (6) 作对数变量换元，取单位测量区间 $[1/2,2]$。若 $r\in[2^j,2^{j+1}]$，则 $[r/2,2r]$ 覆盖此二幂段，故积分给出 (7) 的上盖。各段的严格正性仍由解析性。用可数交集可同时取尽上述 $p,q$，亦可让 $\alpha$ 先在一列穷尽 $(1,\infty)$ 的紧段上取上确界。这里使用的是该轨道稿实际选取的满测集，未声称只凭它的迹谱和式就能对任意轨道得到同一结论。

(7) 允许在两端有很小但非零的全向量差。未得到能与[非固定轨道的正压力积分 (3)](../screen/excursion.md#二分)冲突的反号。
