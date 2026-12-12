# 互离取样与一次位置重复

固定一条实际磁切线。沿用[互离磁根 (1)–(8)](tensor.md)、[任意阶上盖 (1)–(9)](power.md)、[互离取样 (1)–(5)](sample.md)的候选输入。这里把光向动量幂放在输入端。在正位置测度中另取两份有序读数的 Gram 型，允许新位置与自身重复。各算子和记号均针对同一份真面。内积右槽线性，位置窗先取实。

## 归一化及结论

令 $\mathcal O_j$ 为 $j$ 份真面位置两两互异的构形开集，$\mathcal O_0$ 取一点。用 $S$ 记其 $j$ 个下标，$Y=(Y_i)_{i\in S}$，$dM_S=\prod_i M(dY_i)$，$C_S u$ 是[互离根 (1)](tensor.md)的记录导数。取
$$
  \mathcal H_{\rm c}=\bigcup_{R\ge1}
              \mathbf1_{\{A\le R,\ b\ge1/R\}}L^2(\pi),\qquad
  u_j(\phi)=B_\epsilon^* b^{-j/2}\phi,\qquad
       Z_j\phi=\tau^{j/2} C_S u_j(\phi),\qquad \tau=\sqrt2\epsilon .
$$
$\phi\in\mathcal H_{\rm c}$，$B_\epsilon$ 为[大推进][boost]，$E_\epsilon=\tau B_\epsilon A B_\epsilon^*=b+\epsilon^2 a$。各 $\epsilon$ 上 $Z_j$ 是局部二次向量，取值空间用 $d\pi dM_S$。定义
$$
     dP_{j,\epsilon}^\phi=E_\pi[|Z_j\phi|^2 dM_S],\qquad
     P_{j,\epsilon}^{\phi,\psi}\ \text{按右槽线性极化}.
$$
$P_{j,\epsilon}^\phi$ 是[取样稿](sample.md)的 $\nu_{j,\epsilon}^{b^{-j/2}\phi}$。下文 $P_j$ 仅表取样测度，不表物理传递。

在任一 $\epsilon\downarrow0$ 的序列上可沿子列使所有 $P_{j,\epsilon}$ 在紧支连续测试下有局部弱极限 $P_j$。对所需的任意固定有限个阶数可同时取。极限均为置换对称的正算子值测度，在 $\mathcal H=\mathbf1_{\{b>0\}}L^2(\pi)$ 上有
$$
 \boxed{\qquad
       P_0=1,\qquad
       (\operatorname{pr}_j)_*P_{j+1}\le P_j,\qquad
                          [P_j,b]=0 .
 \qquad}                                                           \tag{1}
$$
$\operatorname{pr}_j$ 删除最后一个位置，交换表示与 $b$ 的谱投影交换。固定 $\phi\in\mathcal H_{\rm c}$。还有正测度 $D_j^\phi$ 在 $\mathcal O_j$ 上，$j\ge1$，对前 $j-1$ 个位置对称。用 $D_j^{\phi,i}$ 表示把最后一位置改作第 $i$ 个的置换，故其总量均为 $D_j^\phi(\mathcal O_j)$。有
$$
 \boxed{\qquad
        (\operatorname{pr}_j)_* P_{j+1}^\phi
                 +\sum_{i=1}^j D_j^{\phi,i}\ \le\ P_j^\phi .
 \qquad}                                                           \tag{2}
$$
$D_j^\phi$ 描述已有 $j-1$ 枚互离标记，在它们以外再取两次恰好同一位置的质量。它由以下平方定义。

$s\ge0$，现以 $S$ 表 $s$ 个旧位置。对 $F(Y,x)=p(Y)f(x)$，$p$ 支在彼此互离的小片之积，$f$ 光滑紧支于与这些片互离的区域，记
$$
                W_s(F)\phi
                   =\tau^{(s+2)/2}p(Y) T_{f,S}(u_{s+2}(\phi)).
$$
$T_{f,S}=C_S L_f+2R_{f,S}$ 用[互离根 (2)](tensor.md)。允许有限和，$p$ 连续紧支。$s=0$ 时相应为真面向量。$Z_j,W_s$ 都依赖 $\epsilon$。再取子列后，在这些有限和上
$$
 \boxed{\begin{aligned}
     \lim\langle q Z_s\psi,W_s(F)\phi\rangle
       &= \int \bar q(Y) F(Y,x)\,dP_{s+1}^{\psi,\phi},\\
     \lim\Re\langle W_s(F)\phi,W_s(G)\phi\rangle
       &= \int_{\mathcal O_{s+2}}\!\! F(Y,x)G(Y,z)\,dP_{s+2}^\phi\\
       &\quad+\int_{\mathcal O_{s+1}}\!\! F(Y,x)G(Y,x)\,dD_{s+1}^\phi .
 \end{aligned}}                                                     \tag{3}
$$
首行 $q$ 为旧位置上的任意复连续紧支窗，$\psi\in\mathcal H_{\rm c}$。第二行只取实窗和实部。这里尚未用剖面的无原子性，亦未先设每阶无穷远无质量损失。

## 紧性和光向动量

$u_j(\phi)$ 在 $A\le C/\tau$ 上，$C$ 只需依赖固定的输入带。按[任意阶上盖 (1)](power.md)，每个 $\mathcal O_j$ 的紧片上，$Z_j$ 在该输入带有一致二次上盖。故可对紧片穷尽、可数稠密的窗及各输入带的可数稠密组取对角子列，并用极化和局部一致上盖延拓。真面二次空间可分，也可只对所需的可分闭子空间作上述逼近。各 $P_j^\phi$ 为正 Radon 测度，全位置对称性由 $C_S$ 对称得到。

将物理面沿推进方向平移 $\pm\tau t$，符号取成按 [05 推进约定][limit]共轭后是 $\exp(it(b-\epsilon^2a))$。这是空间平移动量的 Lorentz 变换。$C_S$ 两份核的配对测度在这一平移下将所有位置一并移过同一距离。确实在有限宽度上同时平移读数和磁根即可，参考分母与每根的两份测度权正好消去。传到正高度面柱后按[任意阶上盖 (1)](power.md)可在整个输入带使用。固定紧支连续测试的差一致趋零。$e^{it(b-\epsilon^2a)}\phi\to e^{itb}\phi$ 且仍在同一固定输入带，故
$$
            P_j^{e^{itb}\phi,e^{itb}\psi}=P_j^{\phi,\psi} .
$$
在每个固定输入带，极化后可在两槽间移任意连续的 $b$ 的函数，包括所需的正负幂。这一对易只依靠小的平移，不用估计 $C_S$ 的高阶交换差。

对于 $j=0$，第一边际总量等于 $\|\phi\|^2$，由[取样稿 (1)](sample.md)。$j\ge1$ 时用该稿 (4)，将输入换成 $b^{-(j+1)/2}\phi$。主项的两槽给 $P_j^{b^{-1/2}\phi,b^{1/2}\phi}$，因为 $E_\epsilon-b=\epsilon^2 a$ 在固定输入带一致趋零。由对易这正是 $P_j^\phi$。新增窗值在 $[0,1]$ 且支撑远离旧位置。对旧位置的非负测试，仍用该稿 (5) 的网格和穷尽，即得 (1) 中的边际不等式。它将局部型扩充成 $\mathcal H$ 上的正算子值测度，质量至多一。极化的测度对一般向量由范数逼近确定。谱对易由指数对易延拓。

## 平方上盖和两份新位置

首行 (3) 由[互离根 (3)](tensor.md)的双线性式给出。两输入的 $b$ 指数分别为 $-s/2$ 与 $-(s+2)/2$，按 (1) 各改为 $-(s+1)/2$。对不同的新位置窗 $f,g$，若它们的支撑互离，第二行 (3) 的首项就是[取样稿 (3)](sample.md)的推导。所用旧标签的乘积测试可由乘积窗线性延拓到旧位置连续紧支测试。此时第二项本应为零。为控制相交情形，先证
$$
 \boxed{\qquad
       \limsup_{\epsilon\to0}\|W_s(F)\phi\|^2
                            \le\int |F|^2\,dP_{s+1}^\phi .
 \qquad}                                                          \tag{4}
$$
各处极限沿已经取得 $P_j$ 的序列。

先取 $p(Y)=\prod_{i\in S}p_i(Y_i)$，各窗实光滑，$\chi$ 实光滑紧支于与旧片互离的位置，$\chi=1$ 在 $f$ 的支撑附近。由[任意阶上盖 (7)](power.md)对有限宽度的 $V_S^\ell$ 用两权 $f,\chi$，再按[互离根 (8)](tensor.md)传极限，
$$
       \|W_s(p f)\phi\|^2
           \le \Re\langle W_s(p f^2)\phi,W_s(p\chi^2)\phi\rangle+o(1).
                                                                    \tag{5}
$$
记 $p f$ 为 $p(Y)f(x)$。确实 $f\chi=f$，两根行列式平方乘 $|C|^2$ 的项非负。剩下的 $k$ 项由 $C J_U\Gamma_{Q\times U}$ 上盖，$U$ 是包含 $f,\chi$ 支撑而远离旧片的紧邻域。用[任意阶上盖 (3)](power.md)与 $J_U$ 的条件矩，乘 $\tau^{s+2}$ 后为 $O(\tau^{1-\rho-\nu})$，取 $0<\nu<1-\rho$。此步允许先在能带逼近中丢掉非负项，仅保留 (5)。

对 $s+1$ 个位置使用[互离根 (4)](tensor.md)，各 $h_i=p_i^2$，新位置的 $h=f^2$，分片在新位置用 $\chi^2$，可取 $0\le\chi\le1$，其余分片与之互离。按[任意阶上盖 (8)–(9)](power.md)，除新位置局部项以外，各项实部乘 $\tau^{s+2}$ 后均至少为 $-o(1)$。新位置局部项正是 (5) 右端的配对，第二槽从 $C_S L_{\chi^2}$ 换到 $T_{\chi^2,S}$ 的误差为 $o(1)$，由[任意阶上盖 (2)](power.md)。左边主项按 $b$ 的对易得 $\int p^2 f^2\,dP_{s+1}^\phi$。各平方窗可先以常数归一，故 (4) 对单项成立。

说明有限和的扩充，以免预先把平方上盖用在位置相关的窗上。对一组 $f_l$，在与所有 $f_l$ 互离的旧片积内取局部矩阵测度
$$
      \tau^{s+2}\Re E_\pi\!\left[
               \overline{T_{f_l,S}(u_{s+2}(\phi))}
                         T_{f_k,S}(u_{s+2}(\phi))\,dM_S\right].
$$
其在紧片有一致变差界，故可再取局部弱子列。任意实常向量 $c$ 与此极限矩阵的二次收缩按单项结论由 $\int (\sum_l c_l f_l)^2 dP_{s+1}^\phi$ 在旧位置的边际上盖。确实乘积平方窗的非负和可逼近任意连续非负旧片测试。这是矩阵测度的不等式，故对依赖旧位置的连续 $c_l(Y)$ 也成立，先取简单函数即可。一般有限和在每个旧位置附近只保留在那里可能非零的项，取局部有限覆盖及单位分割。由此得到 (4)，与沿哪一条进一步子列无关。

## 一次重复的测度

对固定 $\phi$，先在可数实稠密窗上抽取第二行 (3) 的实 Gram 极限 $\mathcal B_s$，再用 (4) 延至整个实 $L^2(P_{s+1}^\phi)$。这些有限分离和在紧片上可一致逼近连续窗，故所列每个有限和的极限也存在。由 (1)，
$$
      \mathcal A_s(F,G)=
          \int_{\mathcal O_{s+2}}F(Y,x)G(Y,z)\,dP_{s+2}^\phi
$$
在同一空间上为范数至多一的实对称型。两型的差在 $F,G$ 支撑互离时为零。确实若在旧位置互离则直接为零，若在新位置互离则由 (3) 首项的分离证明。对不交紧支撑取小矩形分割，任意两块在某一坐标分离，再用连续逼近。

因此差型由同一 $L^2$ 上的实乘法给出。为说明，Radon 内正则和连续逼近把互离消去延至互斥事件指标，故代表算子与每枚事件指标的乘法对易，将其作用在常数一上即得乘子。取 $D_{s+1}^\phi$ 为该乘子乘 $P_{s+1}^\phi$。它是正测度且至多 $P_{s+1}^\phi$。确实按新位置 $x$ 分成直径趋零的可数网格片 $Q_l$，对 $\mathcal B_s(F\mathbf1_{Q_l},F\mathbf1_{Q_l})$ 求和，结果在 $0$ 与 $\int F^2 dP_{s+1}^\phi$ 之间。相应的 $\mathcal A_s$ 和趋零，因为 $x\ne z$，且 $\int |F(Y,x)F(Y,z)|dP_{s+2}^\phi<\infty$。故所余的 $\int F^2 dD_{s+1}^\phi$ 在同样的上下盖之间。对旧标签的置换对称直接由 $C_S$ 和 $T_{f,S}$ 给出。这证明 (3) 第二行。

## 能量带来的不等式

再次使用[互离根 (4)](tensor.md)，这次保留全部局部项。$j$ 个位置的权为光滑平方 $h_i$，$f_i$ 各在 $h_i$ 支撑附近为一，彼此支撑互离、皆在 $[0,1]$，$f_0=1-\sum f_i$。两槽取 $u_{j+1}(\phi)$，整式乘 $\tau^{j+1}$ 并取实部。左边由 (1) 给 $\int h_S dP_j^\phi$。右边第一项由该稿 (3) 和[任意阶上盖 (2)](power.md)给
$$
             \liminf \ \ge\ \int h_S(Y) f_0(x)\,dP_{j+1}^\phi .
$$
只对该正项先截无穷远，故暂取下极限。第 $i$ 个局部项按 (3) 第二行，以 $S\setminus i$ 为旧位置、新位置窗取 $h_i,f_i$，各乘旧位置权的共同平方根。把 $C_{S\setminus i} L_{f_i}$ 换成 $T_{f_i,S\setminus i}$ 仍只花 $o(1)$。于是此项的极限为
$$
               \int h_S(Y) f_i(x)\,dP_{j+1}^\phi
                                  +\int h_S(Y)\,dD_j^{\phi,i}.
$$
这里用 $f_i h_i=h_i$。求和后 $\sum_{i\ge0} f_i=1$。乘积平方窗的非负和逼近 $\mathcal O_j$ 上的任意非负紧支连续测试，故得 (2)。

[boost]: ../mirror/boost.md
[limit]: ../../20261211-ising-c4-05/boost/limit.md
