# 任意细胞阵列的有效磁荷极限与精确首根上盖

ising-01 · Lacia。候选。使用[确定切分 (1)–(10)](forest.md)、[三点容量证明的粗层配分商](removal.md#一份固定规模的配分商)、05 端[任意壁 (1)、(10)][wall]、[磁荷的三点能量 (1)][tree]及[固定测度的首根和磁荷 (1)](../walk/charge.md)。本页不要求胞间距离，不预设二点能量或首根余量。不把整个单胞配分本身传到极限。

## 结论

取题定三维模型的实际磁切线 $X_n\to X$，正单位使二点平方根 $g_n\to g$ 在各正距离收敛，$g(1)>0$。每行取有限枚非负有界紧支体窗 $v_i$，支于 $Q_{r_i}(x_i)$，允许任意重叠。写 $J_n=J_{X_n}$，其一次项是总质量。设
$$
     F_{X_n}(v)<1,\qquad v=\sum_i v_i,\qquad
          0\le m_i\le J_n(v_i),\qquad \max_i r_i\longrightarrow0,
             \qquad \mu_n=\sum_i m_i\delta_{x_i}\ \to\ \mu         \tag{1}
$$
末项按局部弱收敛，$\mu$ 局部有限。先假设
$$
        \sup_{n,s>0,x}g_n(s)
           \sum_{\{i:\ x_i\in Q_s(x),\ s/2<r_i\le s\}}m_i<\infty.
                                                                    \tag{2}
$$
例如同档重叠有界且逐胞取 $m_i=\min(J_n(v_i),C/g_n(r_i))$。对任意紧支 $0\le\nu\le\mu$，有
$$
 \boxed{\begin{aligned}
          F_X(\nu)&\le1,\\
          J_X(\nu)-|\nu|&\le
           \liminf_n\Big[J_n(v)-\sum_i J_n(v_i)\Big].
 \end{aligned}}                                                     \tag{3}
$$
端点 $J_X(\nu)$ 按从下递增的非负级数读取，允许正无穷。$F$ 是第一正特征根的**倒数**。若 $\mu$ 支紧可取 $\nu=\mu$。非紧时可取任意紧部再求上确界。第二式保留所有原胞自身的荷，包括 $m_i$ 未使用的部分。没有将不同极限测度的自能先独立相减。

即使不用 (2)，(3) 仍对每一枚总三点能量有限的紧支 $0\le\nu\le\mu$ 成立。更一般地，同一 $\nu$ 若只知道它是这类有限能量子测度的单调极限，也可以使用 (3)。

## 选出有一致细层尾的测度

先说明 (2) 下局部三点能量有限。对任一固定有界盒内的中心，用同质量的均匀球密度摊开。由 05 端[磁荷的三点能量 (1)][tree]，所得三点能量不超过共同常数乘质量。可对边界 $\mu$ 零测的大盒逐一作此事。因 $\max_i r_i\to0$，摊开后仍弱趋于该限制测度。三点核先在离零紧区间取限，近对角可由滑动下幂保证任一固定高度截断的下极限，或只用有限批二幂距离层与开球积分。故限制测度三点能量有限。下文先只用 $\nu$ 的总三点能量有限。

按[三点容量稿](removal.md#支撑概率与两种叶窗)及 Egorov 取递增紧集使限制测度 $\sigma\uparrow\nu$，每份非零 $\sigma$ 都有
$$
     \sup_{x\in\operatorname{supp}\sigma}
            \sum_{j\ge k}\big[g(2^{-j})\sigma(Q_{8\cdot 2^{-j}}(x))\big]^2
                            \longrightarrow0 .                     \tag{4}
$$
确实可对每个误差水平取紧子集再作有限并。球半径可扩大任意固定倍数。对每份这样的 $\sigma$ 有 $B(\sigma)<\infty$，这里 $B$ 是[固定测度稿](../walk/charge.md#符号)中对子测度取上确界的三点能量范数，由首点积分及 (4) 即得。下文固定这份 $\sigma$，先固定 $0<T<1$。

## 逐叶合并原窗

取根盒包含支撑于中心半盒内，按[确定切分 (1)](forest.md)为 $\sigma$ 选无限树。沿用 $r_D,d_D,g_D,b_D,H_D,\mathcal B_D$，但本页树上质量另记 $M_D=\sigma(D)$。由 (4) 及[三点容量稿 (3)](removal.md)有 $\sup_{|D|\ge k}\mathcal B_D\to0$，此处 $|D|$ 是代数。选固定足够深的粗层使各粗胞均满足[确定切分 (4)](forest.md)的门槛，门槛可依赖 $T$。将树截到第 $l$ 层，逐次送 $l\to\infty$。

对任一非空末叶 $D$，可选 $a_D>0$ 使
$$
   \sigma(\{x\in D:d_D(x)>2a_D\})>T M_D,\qquad
                          g(a_D) M_D\le C_T H_D .                  \tag{5}
$$
事实上可取 $2a_D$ 为距壁变量在概率 $\sigma|_D/M_D$ 下的一个小于 $(1-T)/2$ 的固定分位数再除以二。壁为零测，分位数正，在距离不超过该分位数的质量上积分，滑动幂给第二式。内区为开集。固定 $l$ 后，由 (1) 和 $\mu\ge\sigma$，在所有充分晚的行中，此内区中各中心的 $m_i$ 之和均大于 $T M_D$，且它们的全部支撑距壁至少为 $a_D$。这些标签在不同叶之间互不重复。令 $v_D$ 为这些原窗之和，$J_n(v_D)> T M_D$ 由超可加。用
$$
              u_D(t)=s_D(t)v_D,\qquad J_n(u_D(t))=t M_D,
                             \qquad 0\le t\le T
$$
取唯一实增剂量 $s_D(t)\in[0,1)$，空叶始终取零。全体真窗都受原表上盖。

证明 (3) 时可先取右侧下极限的任一实现列。沿它按 $l$ 选 $n=n(l)$ 充分晚，使 (5) 及上面的选择成立，并使使用的全部有限个正尺度上 $g_n$ 与 $g$ 共同可比。由[任意壁 (1)、(10)][wall]，叶上实段的归一给壁读数满足
$$
       \|O_D(t)\|\le C_T H_D,\qquad
       \|E_D(t)\|\le C_T H_D^2,\qquad l_{\rm mag}(O_D(t))=t M_D .
$$
这里 $l_{\rm mag}$ 是除以格胞单位的远端磁泛函，等号按固定表格极限读取。确实叶源全部距壁至少 $a_D$，均分磁荷总量为 $tM_D$，故整个壁费用至多 $C g_n(a_D)tM_D$。这一步允许同一叶内的子窗彼此紧贴。各格上源按固定表磨光或格胞积分，距壁预留一半余量。没有按每枚子窗分别累加给壁常数。

## 保住一整段上的非零分母

给每枚末叶置中心光滑概率窗 $\rho_D$，线度与其边长可比，$w_l=\sum_D M_D\rho_D$。代理输入 $t w_l$ 在 $|t|\le2$ 的逐叶估计完全如[三点容量稿](removal.md#在叶壁逐项核对)。配分 $M_n$ 以 $X_n$ 计算。记 $u(t)=\sum_D u_D(t)$，对粗层各盒 $A$ 记 $u_A,w_{l,A}$ 为相应限制。以 $H_n(f)=\mathcal L_{X_n}(\sin X_n(f))$，置
$$
  (R_l,B_l)(t)=\frac{(M_n,H_n)(u(t))}{\prod_A M_n(u_A(t))},
  \qquad
  (S_l,C_l)(t)=\frac{(M_n,H_n)(t w_l)}{\prod_A M_n(t w_{l,A})}.
$$
[两套消息 (6)–(7)](forest.md)给出
$$
   \sup_{0\le t\le T}\big(|R_l-S_l|+|B_l-C_l|\big)\to0,\qquad
       \sup_l\sup_{|t|\le3/2}(|S_l|+|C_l|)<\infty .                \tag{6}
$$
对配分，这是[粗层配分商 (4)–(5)](removal.md#一份固定规模的配分商)的证明。对磁腿，在同样的粗层给壁乘积上取奇部，代以共同固定宿主盒的局部磁泛函即可。格上 $H$ 的远端测试总能放在全部壁外，故这一步同样精确。两份代理商在开圆盘全纯，各固定表的粗胞配分在此无零。

$R_l$ 实正且在 $[0,T]$ 非增，因为负对数仅留下跨粗胞的正系数。因此任一紧开子列极限 $S$ 在此非负非增，且 $S(0)=1$。若 $S$ 在 $[0,T)$ 有零点，必在非退化区间恒零，矛盾。于是任一固定 $0<t<T$ 下，充分大的 $l$ 有
$$
    \inf_{0\le s\le t} S_l(s)\ge c_t>0,\qquad
    F_{X_n}(t w_l)<1,\qquad
             J_n(u(t))-J_n(t w_l)\longrightarrow0 .                \tag{7}
$$
第二项用了粗胞配分在整段无零，第三项由 (6) 取商。这里只要求固定粗层后的下盖。

## 光滑化与跨标签余项

任取非负紧支光滑概率核 $\varphi$。由平移不变性和凸性，
$$
      F_{X_n}(w_l*\varphi)\le F_{X_n}(w_l),\qquad
      J_n(t w_l*\varphi)\le J_n(t w_l).
$$
第二式由 [09 端虚角 (4)][tube]，见[外加探针稿 (3)](../walk/convex.md#一个有界区域外探针跟随原窗的情形)，沿正窗间线段 $J$ 对有号方向凸。可先有限平均，再以共同紧支窗的连续性过极限，每份固定表用 (7) 的首根余量。$w_l*\varphi\to\sigma*\varphi$ 于紧支光滑拓扑，故由 (7) 先有 $F_X(\sigma*\varphi)\le1/t$。令 $t,T\uparrow1$ 再取磨光上确界，得 $F_X(\sigma)\le1$。因而 $t<1$ 时固定核的极限磁荷可在首根前读取。

另一方面由[虚角非负混合系数][coeff]，
$$
   J_n(v)-\sum_i J_n(v_i)
     \ \ge\ J_n\Big(\sum_D u_D(t)\Big)-\sum_D J_n(u_D(t))
     \ =\ J_n(u(t))-t|\sigma| .
$$
左边保留至少两个原标签，右边只保留跨末叶的标签，且每个原标签剂量只减不增。故由 (7) 与光滑化，原下极限至少为 $J_X(t\sigma*\varphi)-t|\sigma|$。磨光半径趋零得 $J_X(t\sigma)-t|\sigma|$，再令 $t\uparrow1$，得 (3) 对 $\sigma$ 的版本。

最后让 $\sigma\uparrow\nu$。每个固定平滑窗有 $F_X(\nu*\varphi)\le1$。这也保证 $B(\nu)<\infty$，因为任意非零子测度的磨光首根倒数至多为一，故由[首根能量下盖][energy]及能量下半连续性，其三点能量至多为固定常数乘质量。由[固定测度稿](../walk/charge.md#磨光和半径)得 $F_X(\nu)\le1$。对 $0<t<1$，可在上一段先保留固定磨光核让 $\sigma\uparrow\nu$，再磨光半径趋零，最后令 $t\uparrow1$。这避免在变动的奇异测度族上交换极限，完成 (3)。若 $\nu$ 本身只是有限能量子测度的递增极限，仍是同一论证。

[wall]: ../../20261211-ising-c4-05/zero/wall.md
[tree]: ../../20261211-ising-c4-05/zero/carleson.md
[tube]: ../../20261211-ising-c4-09/tube.md
[coeff]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[energy]: ../../20261211-ising-c4-09/limit.md
