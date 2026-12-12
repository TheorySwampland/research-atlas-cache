# 实际原子荷的半轴读数与反向零旋转

ising-02，Lacia。本页固定[原模型](README.md#使用范围)的一枚实际磁切线，采用 07 [窄角读数 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md)、[粒子表示 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/massless/particle.md)与 t16w [相位校正 (2)](../../20261211-conformal-locality/horizon/carrier.md)、[一次对数 (2)](../../20261211-conformal-locality/horizon/threshold.md)及其候选输入。需在同一物理扇区有这些结论。全篇在原切线的 Hilbert 空间给出估计，不用伸缩不变概率。

## 结论

沿用 07 [原子荷 (1)](../../20261211-ising-c4-07-radial-comparison/chart/odd.md) 的表示，测度固定为 $db\,dY/b$，$k=-i\partial_Y$，$2ab=k^2+M^2$。内部谱点 $\omega$ 上的位置概率为 $\rho=\rho_\omega$，真实概率 $p$ 是 $\rho$ 平移 $Y$ 后的结果。记 $w_x=\rho(\{x\})$。重数向量保留，谱测度写作 $d\sigma(\omega)$。$N$ 是保持 $d$ 的反向零旋转生成元，$a=P\cdot d$，$[N,k]=ia$，$N$ 与 $a$ 强对易。记 $N_v=N-vk$，按 t16w 采用与 $N$ 酉共轭的自伴实现，故仍与 $a$ 强对易。

取 $\xi$ 在固定正紧的 $b$ 带和有界的 $k$ 带，内部质量暂不要求有界。给定可测有限测度 $\nu_{b,\omega}(dx)$，允许复值，在此带有一致总变差上盖。记
$$
       F_\nu(b,Y,\omega)=\nu_{b,\omega}((-\infty,-Y]),\qquad
       z=F_\nu\xi,\qquad
       D=\int\frac{db}b\,d\sigma(\omega)
             \sum_{x:w_x>0}|\nu_{b,\omega}(\{x\})|^2
                                      \|\xi(b,-x,\omega)\|^2 .
$$
这里只在带内读 $F_\nu$，真空部分取零。若 $D>0$，则
$$
 \boxed{\qquad
   \lim_{R\to\infty} R\inf_{v,\lambda\in\mathbb R}
         \|\mathbf1_{\{|N_v-\lambda|>R\}}z\|^2=+\infty .
      \qquad}                                                       \tag{1}
$$
而且存在 $0<c<C<\infty,\ c_0>0$，使每个固定 $K>0$ 都有
$$
 \boxed{\quad
 \liminf_{R\to\infty} R
    \inf_{v,\lambda\in\mathbb R}
     \|\mathbf1_{\{|N_v-\lambda|>KR\}}
            \mathbf1_{\{cR^2\le a\le C R^2\}}z\|^2\ge c_0 .
       \quad}                                                       \tag{2}
$$
在 $v=\lambda=0$ 的 (2) 中还能把 $|N|>KR$ 换成
$KR<|N|\le C' R\log R$，其中 $C'$ 也不随 $K$ 改变。下极限中的阈值 $R$ 可以依赖 $K$。

例如 $\nu=b\rho$ 对应完整的半轴光线荷。$\nu=b^n\sum_{w_x>0}w_x^n\delta_x$ 对应实际的 $Q_n(\mathbf1_{(-\infty,0]})$，包括所有正奇数 $n$。两者检验的 $D>0$ 完全等价。在任一有原子的非零谱部分，都可取这种 $\xi$ 使 $D>0$，只需 $Y$ 波为非零带限函数并允许平移中心，内端取检出原子的向量。也可以取 $\nu$ 为单个分位点的单位原子，此时 $F_\nu$ 是 $p((-\infty,0])$ 的阈值投影，$D$ 只计这个分位点恰是原子时的贡献。

## 模型波的识别

置 $h=R^{-1}$，$T_h=e^{-ihk}$，定义
$$
   z_R= \sqrt R(T_h F_\nu T_h^*-F_\nu)\xi
       =\sqrt R\,\nu_{b,\omega}((-Y,h-Y])\xi(b,Y,\omega).
$$
在每个 $b,\omega$ 上取 $\nu^{\mathrm{at}}$ 为 $\nu$ 限制到 $\rho$ 的原子位置，注意它可能只是 $\nu$ 自身原子部分的一部分。相应窄窗向量记为 $u_R$。有
$$
            \|u_R\|^2\longrightarrow D,\qquad
           \langle u_R,z_R\rangle\longrightarrow D,\qquad
                    \sup_R\|z_R\|<\infty .                         \tag{3}
$$
确实把两个位置 $x,x'$ 积分，固定它们时两个 $Y$ 窗相交的长度乘 $R$ 至多一，极限为同点指标。位置相同则取到 $Y=-x$ 的向量密度。带限给 $Y$ 上确界平方对其余变量的可积性，逐点支配收敛即得。

07 窄角模型同样适用于 $u_R$。说明这里所需的扩展。若 $\psi$ 为窄角稿中的容许源，$g$ 为 Schwartz 函数，普通窄窗向量是
$$
        v_R(\psi,g)=\sqrt R\,b\int g(R(Y+x))\,\rho(dx)\,\psi .
$$
设 $g_0=\mathbf1_{(0,1]}$。由刚才的同点计算，
$$
\begin{split}
  &\lim_{R\to\infty}\|u_R-v_R(\psi,g)\|^2\\
  &\quad=\int\frac{db}b\,d\sigma(\omega)\sum_{x:w_x>0}\int_{\mathbb R}
    \left\|\nu_{b,\omega}(\{x\})\xi(b,-x,\omega)g_0(y)
                      -bw_x\psi(b,-x,\omega)g(y)\right\|^2dy .
\end{split}                                                        \tag{4}
$$
两个一般 $L^2$ 窗的异点交叉项也趋零，可先取紧支窗再用 Cauchy 不等式。按 07 [去掉一份缓变荷](../../20261211-ising-c4-07-radial-comparison/massless/ray.md#去掉一份缓变荷)的迹稠密性，右边可任意小。具体先限 $w_x\ge\epsilon$，目标迹取 $\nu(\{x\})\xi(b,-x,\omega)/(bw_x)$。在该片有 $d\sigma\,\rho(dx)\,db/b$ 的二次上盖，允许用质量和横频紧支源逼近。再由 (3) 除去小权原子截断，$g_0$ 用光滑紧频且横频离零的函数在 $L^2$ 逼近。这里没有用 $\nu$ 相对于 $\rho$ 的一致密度。

## 拉回源网

以 $W_h$ 表窄角稿从本切线到相似换元后目标的酉。$W_h^*a_{\rm tar}W_h=h^2 a$，$W_h^* k_{\rm tar}W_h=h k$，$W_h^* N_{\rm tar}W_h=hN$，$W_h v_R(\psi,g)$ 正是 t16w 的窄角响应。由 (4) 及[相位校正 (2)](../../20261211-conformal-locality/horizon/carrier.md#移动谱窗)，每个固定 $K<\infty$ 有
$$
       \sup_{v,\lambda}\|
              \mathbf1_{\{|N_v-\lambda|\le KR\}}u_R\|
                                                \longrightarrow0 .
                                                                    \tag{5}
$$
同样，由[一次对数 (2)](../../20261211-conformal-locality/horizon/threshold.md#结论)及[粒子模型 (2)](../../20261211-ising-c4-07-radial-comparison/massless/particle.md#结论)，
$$
\begin{aligned}
 \lim_{A\to\infty}\limsup_{R\to\infty}
     \|\mathbf1_{\{a/R^2\notin[1/A,A]\}}u_R\|&=0,\\
 \lim_{A\to\infty}\limsup_{R\to\infty}
     \|\mathbf1_{\{|N|>A R\log R\}}u_R\|&=0 .
\end{aligned}                                                       \tag{6}
$$
第一式确实能去掉 $a/R^2$ 近零端，因为粒子模型里该量是 $q^2/(2bw_x)$，$q$ 取 $y$ 的 Fourier 共轭变量，零点无质量。若用该稿的序列空间表述，可在任意违反序列上再取子列与超滤，固定上下端由连续谱窗比较，再以模型中没有零点和无穷端质量得矛盾。三处均先在固定的 $\psi,g$ 上使用已引结论，接着由 (4) 的范数逼近传给 $u_R$，无需已知收敛速度。

## 从增量回到半轴

由 (3)、(5)、(6)，取 $A$ 充分大，令
$$
     P=\mathbf1_{\{a/R^2\in[1/A,A]\}}
                           \mathbf1_{\{|N_v-\lambda|>(K+A)R\}} .
$$
对 $v=\lambda=0$ 的版本还可乘 $\mathbf1_{\{|N|\le A R\log R\}}$。对每个固定 $K$，有
$$
        \liminf_{R\to\infty}\inf_{v,\lambda}\|P z_R\|\ge c_1>0.
                                                                    \tag{7}
$$
事实上 $\langle u_R,z_R\rangle\to D>0$。先以 (6) 把 $u_R$ 去掉的范数取到充分小，再以 (5) 对剩余的低频段作一致消去，配对损失由 $\sup_R\|z_R\|$ 控制，故可取与 $K$ 无关的 $c_1$。

由于 $F_\nu$ 在带内有界且 $k\xi$ 存在，$z_R=\sqrt R(T_h-1)z+O(R^{-1/2})$ 于普通范数。$T_h$ 与 $a$ 强对易，且 $T_h^*N_v T_h=N_v+h a$，由零旋转的协变性得到最后一式，换横轴符号只影响位移符号。在 $a\le A R^2$ 内，位移的绝对值至多 $A R$。故 $\|P z_R\|$ 至多为 (2) 左边投影向量的范数乘 $2\sqrt R$ 加趋零量。若还限制了高端，就把高端增至 $2A R\log R$。结合 (7) 即得 (2)。最后用 $L=KR$，先固定 $K$ 得到 $L$ 乘 (1) 中相应范数平方的下极限至少为 $K c_0$，再任取大 $K$ 即得 (1)。

## 用作反证所缺的上盖

例如固定 $n$，若能在各正紧 $b$ 带的足够多源上证明
$$
     \liminf_{R\to\infty} R
       \|\mathbf1_{\{|N|>R\}}Q_n(\mathbf1_{(-\infty,0]})\xi\|^2
                                                        <\infty ,
$$
且这些源的迹在所有可能的原子位置全系，则该扇区必无原子。这是反向零旋转的一项临界上盖，并非平滑横窗的半阶上盖。现有 [07 局域对易子 (1)](../../20261211-ising-c4-07-radial-comparison/chart/odd.md)没有直接给出它。消去全部原子后仍须处理非原子位置概率，本页未得完整 C。
