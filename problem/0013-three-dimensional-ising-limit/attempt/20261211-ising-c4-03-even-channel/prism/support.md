# 线段支撑与两侧谱支撑的联合反演

ising-max-03，Lacia。给出下一页所需的分布引理，证明不要求核有密度。坐标均为实数。$\mathcal S'$ 表温和分布。对 $E(r,z)\in\mathcal S'(\mathbb R^2)$ 记
$$
        \widetilde E(w,h)=\frac1{2\pi}
                     \iint e^{iwr-ihz}E(r,z)\,dr\,dz .
$$
假设
$$
 \begin{split}
  \operatorname{supp}\widetilde E&\subset
                       \{(w,h):h\in[0,w]\text{ 或 }h\in[w,0]\},\\
  \operatorname{supp}E&\subset\{r\ge\min(0,z)\}.
 \end{split}                                                       \tag{1}
$$
则存在唯一的 $\mu\in\mathcal S'(\mathbb R_\sigma\times\mathbb R_t)$ 使
$$
 \boxed{\quad
      \operatorname{supp}\mu\subset [0,\infty)\times[0,1],\qquad
      E(r,z)=\int\mu(r-tz,t)\,dt .
      \quad}                                                       \tag{2}
$$
右式指 $\int dz\,\langle\mu,\varphi(\sigma+tz,z)\rangle$，可在 $t$ 上乘任意紧支光滑平台覆盖 $[0,1]$。特别 $z\mapsto E(\cdot,z)$ 在温和分布中光滑，任意阶导数有多项式界。反向显然，第一项按 $(w,t)\mapsto(w,wt)$ 推前 $\,\widehat\mu(w,t)$ 即得。此处 $\widehat\mu$ 仅对 $\sigma$ 用正号变换。

## 先在穿孔处恢复

取 $T=\widetilde E$。在 $w\ne0$ 将 $T$ 沿 $(w,h)\mapsto(w,h/w)$ 推前，所得 $U$ 支于 $0\le t\le1$。有温和延拓仍记 $U$，支撑仍在该闭带。具体地，$0<l\le1$，$|w|\asymp l$ 上 $T$ 的有限阶上盖只使 $U$ 的测试代价增加 $C l^{-m}$，某个固定 $m$。这是因为对 $\psi(w,h/w)$ 取导时可先插 $h/w$ 上的固定平台。对 $l\ge1$ 同样只花 $l$ 的固定幂。用光滑二幂分割，在 $|w|<1$ 附近对 $\psi(w,t)$ 减 $w=0$ 的 Taylor 多项式乘固定截断。次数足够大时小端绝对可和。余式延拓保持 $t$ 支撑，因为若测试支在闭带外，Taylor 系数也在那里为零。

令 $\nu$ 为 $U$ 的第一变量逆变换。以 $\mathcal R\nu$ 记 (2) 的积分。$E-\mathcal R\nu$ 的双变换只支在原点，故差是多项式。这也可由原点 Taylor 有限阶估计直接看出。

## 用谱支撑恢复零端

取 $n$ 大于上述多项式的 $r$ 次数，令 $\lambda=\partial_\sigma^n\nu$。有
$$
           \partial_r^n E=\mathcal R\lambda .
$$
由 (1) 次行，$z=0$ 处右侧对 $z$ 的每阶导数都在 $r<0$ 为零。故每个 $j\ge0$，
$$
     \partial_\sigma^j\langle\lambda(\sigma,t),t^j\rangle_t=0
                            \qquad(\sigma<0).                      \tag{3}
$$
注意 $j$ 次矩本身在负半轴上至多是 $j-1$ 次多项式，并不能直接断言为零。不过次数实际有与 $j$ 无关的上限。固定一枚积分为一的光滑紧窗，平移到 $\sigma=-L$ 后配对，所得上盖为 $C_j(1+L)^m$，$m$ 只来自 $\lambda$ 的温和阶数，多项式首项次数不变。

因此再取 $m+1$ 阶 $\sigma$ 导数，所有 $t$ 矩均消失于 $\sigma<0$。紧支分布由其所有矩确定，对 $\sigma$ 先取任意负半轴紧测试便可用整函数 Taylor 展开。故 $K=n+m+1$ 时
$$
       \operatorname{supp}\partial_\sigma^K\nu
                           \subset[0,\infty)\times[0,1] .
$$
从 $-\infty$ 作 $K$ 次原函数得 $\mu$，具有相同的支撑限制且温和。这里对第一变量用 $\sigma_+^{K-1}/(K-1)!$ 卷积，两份均在非负侧，只增加多项式代价。于是 $\partial_r^K(E-\mathcal R\mu)=0$。括号有 (1) 次行的支撑，在每个有界 $z$ 区间都避开一整个左半轴，故该多项式为零。这也证明不存在额外的角点余项。

若 $\mathcal R\mu=0$，由 (3) 对 $\mu$ 在整轴上使用，每个矩都是有左支撑界的多项式，因而为零，得唯一性。

## 另一边的形状

勒紧 $t$ 到 $[0,1-\epsilon]$，可在 $z=r+s$ 的斜线上直接代入，得到
$$
          \int\mu((1-t)r-ts,t)\,dt .                              \tag{4}
$$
不截 $t$ 时，仍可把 (4) 读成 $(r,s)$ 两变量的分布。对 $s>0$ 及 $r$ 的任一紧段，支撑给 $(1-t)r\ge ts$，自动与 $t=1$ 留正距，故此处甚至按 $r$ 分布、关于 $s$ 光滑。到了 $s=0$ 没有这个结论。特别 $\sigma=0,t=1$ 上的分量在 (4) 只给 $s=0$ 的项，不能只靠 $s>0$ 上的公式将其去掉。

