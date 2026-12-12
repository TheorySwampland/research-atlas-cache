# 固定一档高斯噪声的单窗熵分离场律和峰变分

沿用[远隔团 (1)–(4)](cluster.md)及其上游。在[主端标量报告](../screen/report.md)中取第二种读数所对应的同方差高斯相对熵；本页用三维体窗。令 $f\in C_c^\infty(\mathbb R^3)$ 非零非负，在该稿[固定二点单位](cluster.md)下写
$$
 Q_X(f)=E X(f)^2,\qquad S_f=X(f)/\sqrt{Q_X(f)},\qquad
 Y_q=q S_f+\sqrt{1-q^2}\,N,\qquad
 B_{f,q}(X)=D_{\rm KL}(\mathcal L(Y_q)\Vert\gamma).
$$
$N$ 为独立标准正态，$\gamma$ 为其律，报告的精度是 $q^2/(1-q^2)$。$B$ 与磁单位无关。

任意先固定 **一枚** $0<q_0<1$，有下列两点。

* $B_{f,q_0}$ 连续于切线和固定紧支上的窗。全体这些实数决定切线。
* 对[远隔团 (1)](cluster.md)的任一序列，取该页 (2) 同一子列，
$$
       a_l^{-1}\partial_s B_{f,q_0}(\sigma_sX_l)
                   \longrightarrow b_{f,q_0}
                 \qquad\text{局部一致于 }s .                      \tag{1}
$$
极限连续于固定紧支上的非零窗，至少一个 $f$ 的极限非零。

以下先作任意固定噪声下的微分，再用远隔窗把同一噪声送到任意较低的精度。

## Hermite 系数的共同上盖

写 $F(z)=E e^{z S_f}$。用 $\delta$ 表[峰变分 (2)](cluster.md)给出的极限微分。于是 $l_j=\delta E S_f^j$ 满足
$$
 \begin{split}
 l_j&=Q_{X_*}(f)^{-j/2} L_j(f,\ldots,f)
         -\frac{j}{2} E_{X_*} S_f^j \frac{L_2(f,f)}{Q_{X_*}(f)},\\
 \delta F(z)&=\sum_{j\ge4} l_j z^j/j!,\qquad
            |\delta F(z)|\le C_{f,\varepsilon}|z|^4 e^{\varepsilon |z|^2}
                     \quad(\varepsilon>0).
 \end{split}                                                        \tag{2}
$$
第二行同时适用于沿列的 $a_l^{-1}\partial_s F$，常数局部一致于 $s$。确实标准化消去了二次项，奇数项由翻号消去。[远隔团 (3)](cluster.md)给 $|l_j|\le C_f^j(j!)^\theta$、$\theta<1/2$。原矩也有此界，直接用该页磁壳的 $C^j H(\mathbf x)$ 积分即可。固定紧支和范数上盖、$Q$ 有正下盖时常数一致。该页 (4) 前的次数估计还允许固定团数、各团距离趋于无穷时的极限 $L_j$ 使用同一上盖。

设 $H_j$ 为概率式 Hermite 多项式，$p_q=d\mathcal L(Y_q)/d\gamma$。则
$$
    p_q(y)=\sum_{j\ge0} q^j H_j(y)c_j,\qquad
    c_j=[z^j]e^{-z^2/2}F(z)=E H_j(S_f)/j! .                        \tag{3}
$$
右侧和将 $F$ 换为 $\delta F$ 所给级数均在 $L^2(\gamma)$ 中局部一致收敛于 $|q|<1$。由正窗 Wick 界，$|F(z)|\le e^{(\Re z)^2/2}$，所以 $|e^{-z^2/2}F(z)|\le e^{(\Im z)^2/2}$。对微分后级数用 (2)，二者在半径 $r$ 上均至多 $C_\varepsilon(1+r^4)e^{(1/2+\varepsilon)r^2}$。Cauchy 取 $r=\sqrt{j/(1+2\varepsilon)}$，得 $\sqrt{j!}\,|c_j|$ 和 $\sqrt{j!}\,|\delta c_j|$ 的上盖为 $C_\varepsilon(1+j)^3(1+2\varepsilon)^{j/2}$。该级数确实是密度，因与 $e^{zy-z^2/2}$ 配对得 $e^{-q^2z^2/2} F(qz)$。逐项取任意一枚切线的尺度微分也可用同样上盖，例如直接将光滑窗缩放后微分，矩的 $C_f^j(j!)^\theta$ 界保留。标准化后无需对磁单位微分。

由高斯核和 Jensen，
$$
 (1-q^2)^{-1/2}e^{-q^2(y^2+1)/(2(1-q^2))}
            \le p_q(y)\le (1-q^2)^{-1/2}e^{y^2/2}.
$$
所以对固定 $q$，密度的二次收敛给出对数的任意有限次收敛。对两密度用线段积分，沿线段仍有该对数上盖。因此微分为
$$
      b_{f,q}=\int \delta p_q\log p_q\,d\gamma .                    \tag{4}
$$
由 (2)–(3) 和逐阶收敛得到 (1) 及所述连续性。

## 首个变化阶

当 $m\ge4$ 偶且 $l_j=0$ 于 $j<m$ 时，有
$$
       b_{f,q}=\frac{\kappa_m(S_f)l_m}{m!}q^{2m}+o(q^{2m})
                                    \qquad (q\to0).                 \tag{5}
$$
若 $X,Z$ 的 $S_f$ 矩在 $m$ 阶以下相同，则
$$
       B_{f,q}(X)-B_{f,q}(Z)=
           \frac{\kappa_m(S_{f,X})^2-\kappa_m(S_{f,Z})^2}{2m!}\,
                        q^{2m}+o(q^{2m}).                           \tag{6}
$$
对任一固定有限 $p\ge2$，(3) 的级数在足够小的 $q$ 下收敛于 $L^p$，由 $\|H_j\|_p\le(p-1)^{j/2}\sqrt{j!}$。于是 $\log p_q$ 可在 $L^2$ 作任意固定阶展开。具体可对 $1+(p_q-1)$ 作有限 Taylor，余项用 $|p_q-1|^{k+1}(1+p_q^{-k-1})$ 和上述下界。$q^d$ 的对数系数为至多 $d$ 次多项式，$y^d$ 的系数为 $[z^d]\log(e^{-z^2/2}F(z))$，在 $d\ge3$ 为 $\kappa_d/d!$。在 (4) 中，$\delta p_q$ 从 $q^m l_m H_m/m!$ 开始，每个 $H_j$ 与低于 $j$ 次的多项式正交，故有 (5)。对 (6) 沿两密度的线段积分。线段就是潜在输入作概率混合，低阶不变，$m$ 阶累积量仿射，对 $q^{2m}$ 的系数积分给出 (6)。

对任意这样的 $f$，$\kappa_{2j}(S_f)$ 均有严格符号 $(-1)^{j-1}$。先看四阶。原格零场的四阶截断矩非正，且在 $f>0$ 的小球内可取 $x,y,z$ 互异，沿 $x'\to x$，由[短磁对 (3)][pair] 得
$$
        \kappa(X(x),X(x'),X(y),X(z))
                        \to -2K(x,y)K(x,z)<0 .
$$
分离连续性和 Wick 上盖故给 $\kappa_4(S_f)<0$。再用原格[正窗 Lee–Yang 乘积 (2)][zeros]。在标准化单位，若 $\nu_i$ 是各正虚零点高度的逆平方，计重，则 $\sum\nu_i=1/2$，$\kappa_{2j}=(-1)^{j-1}(2j)!\sum_i\nu_i^j/j$。由四阶在极限严格负，$\max_i\nu_i$ 离零有距，每个固定阶经矩收敛传递即得结论。

## 一档噪声给出全部较低精度

固定 $0<\lambda<1$、$\eta=\sqrt{1-\lambda^2}$，置
$$
       f_{m,R}=\lambda f+\frac{\eta}{\sqrt m}
                         \sum_{i=1}^m \tau_{i R e_1}f .
$$
对任意切线和 (1) 的峰变分，分别有
$$
 \boxed{\begin{aligned}
      \lim_{m\to\infty}\lim_{R\to\infty} B_{f_{m,R},q_0}(X)
                                &=B_{f,\lambda q_0}(X),\\
      \lim_{m\to\infty}\lim_{R\to\infty} b_{f_{m,R},q_0}
                                &=b_{f,\lambda q_0}.
 \end{aligned}}                                                     \tag{7}
$$
先固定 $m$。由普通聚类和[极限变分聚类 (4)](cluster.md)，$Q(f_{m,R})$ 趋于 $Q(f)$，其变分趋于 $L_2(f,f)$。标准化矩及其变分因而分别趋于独立副本对应的系数，母函数为
$$
  F_m(z)=F(\lambda z)F(u)^m,\qquad
  \delta F_m(z)=\delta F(\lambda z)F(u)^m
               + m F(\lambda z) F(u)^{m-1}\delta F(u),\qquad
                      u=\eta z/\sqrt m .
$$
前述固定团数的界可在 (3)–(4) 传过此极限。再让 $m\to\infty$，两式分别趋于 $F(\lambda z)e^{\eta^2z^2/2}$ 与 $\delta F(\lambda z)e^{\eta^2z^2/2}$，因 $m\,\delta F(u)=O_z(m^{-1})$。这一步也有一致的 Hermite 界。把 $e^{-z^2/2}$ 按 $\lambda^2+m\eta^2/m=1$ 分给各因子，普通因子仍用实部 Wick 界，只有微分的那个用 (2)，故两式乘 $e^{-z^2/2}$ 后在半径 $r$ 上仍至多 $C_{f,\varepsilon}(1+r^4)e^{(1/2+\varepsilon)r^2}$，与 $m$ 无关。由 (3)–(4) 即得 (7)。第二式的峰列极限在两个远隔极限之前。

由 (5)–(7) 和严格符号，若所有窗在 $q_0$ 下的 $B$ 相同，则分别对每个 $f$ 逐阶得到全部标准化矩相同。同样，(1) 的极限若对所有窗为零，则每个 $f$ 的所有 $l_j$ 为零。

## 恢复磁单位

最后排除因各窗分别标准化而损失非平凡方向的可能。记 $U_X(f)=\kappa_4(X(f))$ 为未按单窗标准化的四次型。在非负窗张成的某个有限维空间中，$Q_X$ 是实不可约二次型，且 $Q_X\nmid U_X$。二者在扩大空间后仍成立。

取正窗 $g$，及收缩到距其支撑正距一点的非负光滑概率窗 $h$。$Q_X(h)\to\infty$，$Q_X(h,g)$ 有界，故二次型在这两维上正定。若可整除，写 $U=QP$，则 $P(g)<0$、$P(h)\le0$。$U(h,g,g,g)$ 一致有界，由 Wick 和分离性。比较一次交叉项得 $P(h,g)=O(1)$。又由[短磁对 (3)][pair]与 $X(g)^2$ 配对知 $U(h,h,g,g)$ 一致有界，但
$$
       6 U(h,h,g,g)=Q(h) P(g)+Q(g)P(h)+4 Q(h,g)P(h,g)
                         \to-\infty
$$
矛盾。因此某个固定小窗即可。这里 $Q(\cdot,\cdot)$、$P(\cdot,\cdot)$ 等表示对称极化。

在任意包含上述空间、参考对和其余有限枚正窗的实线性空间上，由正组合的恒等式延拓成多项式恒等式。若两场所有标准化四次矩相同，则 $U_X Q_Z^2=U_Z Q_X^2$。实多项式环唯一分解迫使 $Q_Z$ 是 $Q_X$ 的常数倍，由同一参考对固定为一。若所有 $l_4=0$，则 $(\delta U)Q=2U\,\delta Q$，同理 $\delta Q$ 是 $Q$ 的常数倍，参考对使其为零。故前节的全部标准化矩分别给出全部原矩相同或全部 $L_j$ 为零，极化可取任意实光滑紧支窗，因其均为两个非负窗之差。前者由指数矩确定全场，后者与[远隔团 (2)](cluster.md)的非零性矛盾，证明完毕。

[pair]: ../../20261211-tangent-uniqueness/defect/thermal-slope.md
[zeros]: ../../20261211-tangent-uniqueness/field/zero.md
