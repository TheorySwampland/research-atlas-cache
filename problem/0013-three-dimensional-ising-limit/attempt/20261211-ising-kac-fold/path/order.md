# 软腿抛物线荷的谱序

沿用[三时间稿 (1)–(7)](triangle.md)的题定模型、符号和候选前提。以下把其 (1) 中的 $L/2$ 提到 $L$。在 $\mathcal P$ 上，$\mathbf1_{\operatorname{Ran}J}=JJ^*$，$\mathcal E=\ker b\cap\mathcal P$，$K=Q|_{\mathcal E}$。

## 结论

$$
 \boxed{\qquad
    \mathbf1_{\{Q<L\}} J(1\otimes \mathbf1_{\{K\ge L\}})=0,\qquad
    J^*e^{-\tau Q}J\le 1\otimes e^{-\tau K}
                                   \quad(L,\tau>0).
      \qquad}                                                       \tag{1}
$$
首式等价于 $J(1\otimes \mathbf1_{\{K\ge L\}})J^*\le\mathbf1_{\{Q\ge L\}}$，在全 $\mathcal P$ 上成立。常数一已由 $\psi=\Omega_X$ 的情形决定。第二式由首式对层积分得到，以下先证单个张量上的上盖。$J$ 的像未要求约化 $Q$。

## 两份不同向量

记 $C_\psi=W_\psi(i\tau)=J_\psi^*e^{-\tau Q}J_\psi$。固定 $\eta\in\mathcal E$ 并置
$$
                    x(\eta)=\sup_{\|\psi\|=1}
                                      \langle\eta,C_\psi\eta\rangle.
$$
有 $0\le x(\eta)\le\|\eta\|^2$。取右、左两楔内的紧定位 $A,B$，令 $\psi=A\Omega_X,\ \varphi=B\Omega_X$。在三时间稿 (4) 之前的 $F_R$ 中取两槽同一 $\eta$。则有
$$
 \boxed{\quad
    \lim_{R\to\infty}\langle\eta,F_R(i\tau)\eta\rangle
       =\langle e^{\tau K/2} C_\psi\eta,
                         e^{\tau K/2} C_\varphi\eta\rangle .
      \quad}                                                        \tag{2}
$$
确实右侧的两个向量都存在，已由三时间稿 (2) 保证。因而在 $0\le\Im y\le\tau$ 有连续函数
$$
   \langle e^{\tau K/2} C_\psi\eta,
                e^{-i(y-i\tau)K}e^{\tau K/2} C_\varphi\eta\rangle ,
$$
开带内全纯，下边与该稿 (4) 的极限配对一致。由实开段的边值唯一性，所有开带正常族极限都是这个函数。

上端 $y=i\tau$ 还要把极限送到边界。回到 $F_R$ 的原积分，若 $y=ih$，$0<h<\tau$，两外因子为 $e^{-(\tau-h)Q}$，分别与 $A\eta,B_v\eta$ 直接相接。第一份作用在固定向量，第二份误差满足
$$
  \|(e^{-(\tau-h)Q}-1) B_v\eta\|
            =\|(e^{-(\tau-h)Q}-1) B\eta\|,
$$
因为 $\eta\in\ker b$，且 $Q$ 与 $b$ 强对易。中间 $e^{-hQ}$ 在 $\tau$ 处还按算子范数连续。于是固定 $A,B$ 时两外误差与中间误差对 $R$ 一致趋零，得 (2)。

## 以上确界控制自己

在 $i\tau$ 处，$F_R$ 就是对 $C_{AB_v\Omega_X}$ 的平均，因 $A,B_v$ 对易。故由 (2)
$$
  |\langle e^{\tau K/2} C_\psi\eta,
                         e^{\tau K/2} C_\varphi\eta\rangle|
         \le x(\eta)\|\psi\|^2\|\varphi\|^2 .
$$
这里用了物理真空中 $\|AB_v\Omega_X\|^2$ 由 $v\in[-R,0]$ 所取的平均趋于 $\|\psi\|^2\|\varphi\|^2$。可先把 $B_v^*$ 移过 $A^*A$，再在两槽间取平均投到物理 $\ker b=\mathbb C\Omega_X$，或直接用[零向平均 (3)](nullmean.md)。

不等式可延拓到任意两份物理向量，尤其允许 $\varphi=\psi$。事实上 $\psi\mapsto e^{\tau K/2}C_\psi$ 是连续的算子值二次型。用三时间稿 (2) 对四份极化项和给定两方向的伸缩，有其半双线性极化的上盖 $2\|\psi_1\|\|\psi_2\|$。故可以分别从右楔、左楔逼近，次数和算子范数都不需一致。于是
$$
 \begin{aligned}
    \|e^{\tau K/2}C_\psi\eta\|^2&\le x(\eta)\|\psi\|^4,\\
    \langle\eta,C_\psi\eta\rangle^2
       &\le \langle\eta,e^{-\tau K}\eta\rangle\, x(\eta)\|\psi\|^4 .
 \end{aligned}
$$
对单位 $\psi$ 取上确界得 $x(\eta)\le \langle\eta,e^{-\tau K}\eta\rangle$。反向取物理真空即等号。若 $K\ge L$ 在 $\eta$ 上成立，则
$$
             \langle J_\psi\eta,e^{-\tau Q}J_\psi\eta\rangle
                          \le e^{-\tau L}\|\eta\|^2\|\psi\|^2 .
$$
令 $\tau\to\infty$，再取张量的闭张成得 (1) 首式。取补、压回张量空间，并按 $\tau e^{-\tau L}\,dL$ 积分得整份第二式。

## 对原序列外变量的推论

若实际原列已去真空，令
$$
                      Z_i=\sqrt{b_i}Y_i,\qquad r_i=k_i/\sqrt{b_i}.
$$
即使 $b_i\to0$，仍有 $Z_i^2\le Q_i,\ r_i^2\le2a_i$。$Z_i$ 是 $r_i$ 的 Fourier 对偶。在 $\mathcal E\ominus\mathbb C\Omega_X$ 上，对 $L,d>0$ 有
$$
        \|\mathbf1_{K\le L}\mathbf1_{a\le d}\|
                      \le C \min(1,(Ld)^{1/4}) .                    \tag{3}
$$
先在每个原网对 $Q_i\le L$ 的向量和 $a_i\le d$ 的向量取配对，前者 $|Z_i|\le\sqrt L$，后者 $|r_i|\le\sqrt{2d}$。一维 Fourier 积分核的 Hilbert–Schmidt 上盖按 $b_i$ 固定使用即得常数。传递时对两个向量分别用连续谱截断，先略放宽端点再取极限。$E$ 与原列真空投影的补对这些谱演算都约化。

记 $\mathcal E_s=\mathcal E\ominus\mathbb C\Omega_X$，$J_s$ 是 $J$ 在相应张量空间的限制。物理平移的交织给
$$
              M_{\rm tot}^2=M_X^2\otimes1+2 b_X\otimes a_s,\qquad
                         a_s=a|_{\mathcal E_s}.
$$
确实总纵动量为 $b_X$，横动量为 $k_X$，因为 $b_s=0$。故在总 $b\ge b_0>0$ 上，由 (1)、(3) 得
$$
   \boxed{\quad
     \|\mathbf1_{Q\le L} J_s\mathbf1_{\{M_{\rm tot}\le t,\ b\ge b_0\}}\|
                        \le C\min(1,(L t^2/b_0)^{1/4}).
          \quad}                                                    \tag{4}
$$
特别地，当外部 $b$ 固定在正紧段，$Q\le R^2$ 时右侧为 $O(\sqrt{Rt})$。证明只在 $J_s$ 的输入插入 $\mathbf1_{K\le L}$，不需要 $Q$ 与质量交换。对输入在放大像外、先按 $Q$ 截再投到该像的情况，(4) 没给出与质量和放大像投影任意换序的权限。
