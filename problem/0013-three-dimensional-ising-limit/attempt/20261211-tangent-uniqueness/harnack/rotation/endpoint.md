# 位移差有界时的全重数调和初值

Lacia，t16v。候选推导。采用 10 [一次位移差 (1)–(6)][inc]、[入口 (1)–(8)][inlet]、[径向比较 (4)][green]，t16y [变化起点和历史 (1)–(2)][history]、[双楔测试 (1)–(9)][initial]、[全内部质量 (1)–(3)][rest]及各自上游。这里把 t16y 稿要求的历史上盖放宽到 10 **位移差**所给的端点。关键是对一般局域测试也用角宽比，另在极限的长度图中保留一次真正的积分。无需任何首态输入。

## 入射假设与结论

写 $Y$ 为实际切线，$K_Y$ 为磁二点，$K_Y(1)=1$。沿用 10 的无穷远磁源 $U=(A_Y+C_Y)^{-1}\Lambda_\infty$、$P_Y$ 为第一轴水平动量、$p_Y$ 为水平动量模、$C_Y$ 为真面二次位置型。$m_Y(p)$ 是其径向梯度密度除以 $p W(p)^2$，见 [10 高频源 (2)][source]。记
$$
  \mathcal N_Y(R)=K_Y(1/\sqrt R)
       \left(\|e^{P_Y}U\|^2
              -\|e^{(1-1/(2R))P_Y}U\|^2\right),\qquad
  J_Y(p)=\frac{K_Y(1/\sqrt p)}{\sqrt p},\qquad
  D_Y(p)=J_Y(p)m_Y(p).
$$
设 $R_j\to\infty,\ X_j=(Y_j)_{[1/\sqrt{R_j}]}\to X$。只要求
$$
             \sup_j\mathcal N_{Y_j}(R_j)\le B<\infty .             \tag{1}
$$
取 [10 位移稿][inc] 所用的推进弱极限中的相容初值 $C$，不与真面的型 $C_Y$ 混同。则对内部质量 $M$、真长度 $\Lambda$、磁嵌入 $I$ 和任意偶 Schwartz 质量窗 $f$ 有
$$
 \boxed{\begin{aligned}
       \|(1+\Lambda)^{-1/2}C\|&\le C_B,\\
             \cos(v M)C&=C\qquad(v\in\mathbb R),\\
       \langle I f,C\rangle&=\frac{\overline{f(0)}}{2\sqrt{2\pi}},\\
     2\pi\|e^{-q\Lambda^2/2}C\|^2
                   &\le \liminf_j J_{Y_j}(R_j)m_{Y_j}(R_j q)
                                                   \qquad(q>0).
 \end{aligned}}                                                     \tag{2}
$$
下极限总沿给定此初值的子列。第二行按第一行的长度图反对偶解释。首、次两行是此处需另核的部分。

## 临界长度图

以下常略去 $j$。由 [10 位移稿 (4)–(5)][inc]，设 $W_Y(q)=J_Y(R)m_Y(Rq)$，则
$$
   \int_{3/R}^1 q^{-1/2}W_Y(q)dq\le C_B,\qquad
   W_Y(q)\le C_B\max(1,q^{-1/2})\qquad(Rq\ge3).                    \tag{3}
$$
第二项只用非增性。第一次积分不可以由第二项直接代替。按同稿的临界小端论证，(2) 末两行成立。将末行乘 $q^{-1/2}$ 在 $(0,1)$ 积分，用 Fatou 与 (3)，得到
$$
   \int_0^1 q^{-1/2}\|e^{-q\Lambda^2/2}C\|^2dq\le C_B .
$$
因 $\int_0^1 q^{-1/2}e^{-q\lambda^2}dq\asymp(1+\lambda)^{-1}$，得 (2) 首行。对
$$
 \mathcal V=H^1(\mathbb R_k;\mathcal K)
                     \cap L^2(dk;\operatorname{Dom}\Lambda)
$$
有 $\mathcal V\hookrightarrow C_0(\mathbb R_k;\operatorname{Dom}(1+\Lambda)^{1/2})$。这正是 [双楔测试 (4)][initial] 的端点，由
$\int(1+\lambda^2+\xi^2)^{-1}d\xi=\pi/\sqrt{1+\lambda^2}$ 作 Cauchy 即得，先用光滑截断，后按图稠密延拓。故该稿所用的 $k=0$ 迹仍连续。仅有 (3) 次式一般不够这一步。

## 共同角宽

按[双楔测试][initial]取
$$
    r=\sqrt R=(\epsilon^{-1}+\epsilon)/\sqrt2,\quad
       sR=1+\epsilon^2,\quad G=g_{X_j}(r),\quad
       Z_s=e^{(1-s)P_Y}U^+,\quad
       H_h z(b,k)=z(b/h,k).
$$
$U^+$ 是 10 的高通版本。取该稿的紧右楔群光滑测试 $z$、其沿推进的 Gaussian 卷积 $\psi$，以及 $\phi=(ab)^N\psi$，$N$ 是可以固定得充分大的整数。$a,b$ 为 $X_j$ 的两个光动量。以 $\mathcal R$ 表水平旋转的实群导数，$\mathcal Q(v)=C_Y[v]^{1/2}$。当 $h\ge1$，$H_h^{-1}\mathcal R H_h$ 是两个固定零旋转导数的线性组合，其系数分别为常数乘 $h,h^{-1}$。因此
$$
                  \mathcal R H_h\phi=h H_h\widetilde\phi_h,
$$
其中 $\widetilde\phi_h$ 是有限个固定模板以有界系数组合。每个模板包含 $(ab)^{N-1}$，余项只多固定的光动量多项式和至多一次群导数。这由对 $(ab)^N$ 求一次导数得到。导数穿过 Gaussian 时只改变为乘固定指数的核，仍可用 05 [双楔二次尾][tail]、[初值稿 (3)][initial]及[变化起点稿][history]的共同测试上盖。所用模板总数与 $r,h$ 无关。

在 $r^\kappa\le h\le\rho/\epsilon$，$0<\rho<1/4$，取初值稿 (8) 的分片，改为按 $p_Y/(rh)$ 径向分割，非中心片为二幂 $\ell\gtrsim1/h$，中心片半宽 $O(1/h)$。以 $\eta_\ell$ 表乘子，$\phi_{h,\ell}=\eta_\ell H_h\phi$。此时有
$$
 \begin{aligned}
  \|\phi_{h,\ell}\|+(rh)^{-1}\|A_Y\phi_{h,\ell}\|
           +(r/h)^{1/2}\mathcal Q(\phi_{h,\ell})
                    &\le C_N\min(1,\ell^N),\\
       (r/h)^{1/2}\mathcal Q(\mathcal R\phi_{h,\ell})
                    &\le C_N h\min(1,\ell^{N-1}).                  \tag{4}
 \end{aligned}
$$
中心片用 $\ell=1/h$。核对改分割后首行，只需在 $\ell\le1$ 时展开
$$
      H_h b=(\sqrt2 P_Y/(rh))H_h+h^{-2}H_h a .
$$
在径向片上 $|P_Y|\le p_Y\le C rh\ell$，故每个单项式中水平乘子 $\eta_\ell(\sqrt2 P_Y/(rh))^{N-j}$ 及其导数的上盖仍分别为 $C_N\ell^{N-j}$ 和 $C_N\ell^{N-j}/(rh\ell)$。中心片取光滑平顶。余下与初值稿 (8) 相同。第二行利用径向乘子与旋转对易，将第一行用于刚才的模板。

写 $\mathcal G(v)=\nabla_{\mathbf p_Y}\widehat{D_Y^{\rm grad}v}$，其中 $D_Y^{\rm grad}$ 是物理梯度。把标记空间和向量指标随角 $\varphi$ 一起旋回，模不变，角导数对应 $\mathcal G(\mathcal R v)$，见 10 [两种角宽 (3)–(4)][sector]。这一步只需旋转的型图导数，$\mathcal R v$ 在型图内可按旋转谱截断验证。对非中心片，由圆周的一维 Sobolev 不等式，
$$
 \boxed{\quad
       \|e^{-c p_Y\varphi^2}\mathcal G(\phi_{h,\ell})\|_2
           \le C_{N,c}(h/r)^{1/2}
                   (h/(r\ell))^{1/4}\min(1,\ell^{N-1}).
       \quad}                                                       \tag{5}
$$
确实角权的平方积分至多 $C_c(rh\ell)^{-1/2}$。对旋回后的向量值角函数，角上确界的平方至多 $C\|f\|_2(\|f\|_2+\|f'\|_2)$，先在角上用，再在半径上 Cauchy。代入 (4) 得 (5)。增益来自 $h$ 和 $(rh\ell)^{1/2}$ 的比，无需二阶以上的位置矩。

## 从中间推进到目标

令 $I_r(h)=G^{-1}\langle H_h\phi,Z_s\rangle$。先按初值稿 (5)–(6)，有 $I_r(r^\kappa)=o(1)$，其中 $\kappa$ 固定充分小。这一段只用 $G\gtrsim r^{-\beta},\ \beta<3/4$、固定局域测试及 $Z_s$ 的普通图，不涉及 $\tau<1/2$。在非中心片用 $L=c_0 rh\ell$ 的径向高通 $\chi_L$，$c_0>0$ 固定小，确保平台覆盖 $\eta_\ell$ 的支撑并留余量。由初值稿 (7) 和 (3)，
$$
   G^{-1}\left(\|\chi_L Z_s\|+
         \|e^{c p_Y\varphi^2}\mathcal G(\chi_L Z_s)\|_2\right)
      \le C_B (r/(h\ell))^{1/4}
                   \max(1,(r/(h\ell))^{1/4}).                     \tag{6}
$$
角权取充分小的固定 $c>0$，只在 $\mathcal G$ 之后乘。确实 $\chi_L$ 径向，旋回后这份梯度仍为 10 [两种角宽 (5)][sector] 的三列组合。逐个半径作 Gram 比较，重权范数由无权范数上盖。无权上盖是 $C L^{-1/4}m_Y(L/2)^{1/2}$，再以 $G^{-2}=r J_Y(R)$ 及 (3) 即得。

在初值稿 (5) 的位置配对使用 (5)、(6)，另一能量项用 (4) 首行和 (6)。令 $\lambda=h/r<1$。这两项除以 $G$ 后，对每个非中心片分别至多为
$$
 C_{N,B}\min(1,\ell^{N-1})
 \left[
       \lambda^{1/2}(\lambda/\ell)^{1/4}
                      +\lambda
 \right](\lambda\ell)^{-1/4}\max(1,(\lambda\ell)^{-1/4}).
$$
在 $\lambda\ell\le1$ 和 $\lambda\ell>1$ 两段各按二幂求和，合计至多 $C_{N,B}\lambda^{1/4}$。中心片和源项按初值稿同段取 $N$ 充分大，在 $dh/h$ 下只余 $o(1)$。因此
$$
      \limsup_{r\to\infty}|I_r(\rho/\epsilon)|
                           \le C_{N,B}\rho^{1/4}.                   \tag{7}
$$
这替换了初值稿 (9) 在 $\tau=1/2$ 时丢掉的严格正幂。

最后按该稿的[零横动量迹][initial]，在固定 $\rho$ 用 $sP_Y$ 的光滑截断，先送 $r\to\infty$ 再去截断。所删低段可用原来的**第一轴**分片 (8)，取 $\tau=1/2$ 后仍由 $\ell^N$ 求和，固定 $\rho$ 不要求 $\rho$ 的额外幂。用本页的端点长度图和 (7) 送 $\rho\downarrow0$，得该稿 (2)。依[变化起点稿][history]的共同核及 [全重数稿 (1)–(3)][rest]，得 (2) 的第二行。最后一步用 $d=1/2$，质量余弦波在长度图上只增长 $C(1+|v|^{1/2})$，所以 Fourier 支在零点的多项式仍只能为常数。

**界限。** (1) 是沿所用列的绝对上盖。若只给相对归一化而归一因子发散，磁零点配对可能消失，不能直接用下篇的[小长度排除](history.md)。已局部复核端点图的可积性、旋回后的导数以及两种分片的适用段，未独立审定长链。

[inc]: ../../../20261211-ising-c4-10-replica-coupling/orbit/increment.md
[inlet]: ../../../20261211-ising-c4-10-replica-coupling/orbit/inlet.md
[green]: ../../../20261211-ising-c4-10-replica-coupling/orbit/green.md
[source]: ../../../20261211-ising-c4-10-replica-coupling/orbit/source.md
[sector]: ../../../20261211-ising-c4-10-replica-coupling/orbit/sector.md
[history]: ../../../20261211-scale-rigidity/sphere/history.md
[initial]: ../../../20261211-scale-rigidity/sphere/initial.md
[rest]: ../../../20261211-scale-rigidity/sphere/rest.md
[tail]: ../../../20261211-ising-c4-05/energy/tail.md
