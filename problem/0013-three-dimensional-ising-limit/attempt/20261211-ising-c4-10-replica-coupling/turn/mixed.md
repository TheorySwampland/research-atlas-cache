# 一翼任意局域操作，另一翼读全体经典记录

ising-max-10，Lacia。采用[低能量面观测 (1)–(3)](report.md)及[两岸制备 (1)–(2)](flank.md)（b41e9059）和各自候选前提。题定实际切线，真实物理能量 $H$，$P_E=\mathbf1_{H\le E}$。下述混合代数比检验每份乘积强。此处没有断言两翼可同时作任意量子操作。

## 无秩代价的接口

给定单位向量 $Z$，零时面上 $\mathcal A$ 是任意一翼的局域代数，$B$ 是另一翼的半宽 $R$ 方片，按低能量面观测稿取 $B_1,h,D_a,D_{a+20d}$。要求 $\mathcal A\subset\mathcal M(D_{a+20d})'$。假设有收缩 $C_A,C_B$ 分别与 $\mathcal A,\mathcal M(D_{a+20d})$ 对易，
$$
    \|C_j\Omega-Z\|\le\epsilon,\qquad
      \|(C_A-C_B)P_E\|+\|(1-C_A^*C_A)P_E\|\le\epsilon .
$$
令 $\mathcal D(B)$ 为只读 $B$ 记录的乘法代数，$\delta>0$ 按低能量面观测稿。若 $t$ 满足该稿 (3) 的范围，$Et>1$，则
$$
 \boxed{\qquad
   \|\omega_Z-\omega\|_{(\mathcal A\vee\mathcal D(B))_*}
       \le C\left[\epsilon+(1+a/d)t/d+
            (R/h)(t/h)^{p-1}+(R/t)(Et)^{-\delta}\right].
        \qquad}                                                      \tag{1}
$$

先取 $\sum_i A_i P_i$，$A_i\in\mathcal A$ 任意收缩，$P_i$ 是 $B$ 一份有限分割的指示乘法。其范数至多一。将 $Z$ 换成 $C_B\Omega$，误差至多 $2\epsilon$。于是可用观测稿 (3)，取
$$
                    X_i=C_B^* A_i C_B\quad\text{或}\quad A_i .
$$
这两份真空测试之差给所需态差，允许花 (1) 中间两项把 $P_i$ 换为 $K_i^2$。令 $u_i=K_i\Omega$，则 $\sum_i\|u_i\|^2=1$，还须比较
$$
               \sum_i\langle C_B u_i,A_i C_B u_i\rangle
                  \quad\text{与}\quad
               \sum_i\langle u_i,A_i u_i\rangle .
$$
将两枚 $C_B$ 换成 $C_A$，按直和空间的 Cauchy 至多付 $2\epsilon+4(\sum_i\|(1-P_E)u_i\|^2)^{1/2}$。$C_A$ 可以移过 $A_i$，去掉 $C_A^*C_A$ 也只付同类费用。$E$ 取观测稿 (2) 的 $1/l$ 即得 (1)。最后两翼代数是空间张量积表示，按 t16x [中间因子 (1)](../../20261211-ising-kac-fold/modular/factor.md)。经典侧有限分割生成全侧，有限和的单位球强稠密，或用经典侧的有限分割条件期望。无需估计指数多的乘积项。

## 随频率收紧间隔

用平移后的平楔，缝心取 $x=0$。设两枚制备分别与 $x>h$ 和 $x<-h$ 的零时面代数对易，$R\ge h$。两片取在
$$
                  10h<\pm x<R,\qquad |y|<R .
$$
$B$ 可用半宽 $R$、靠缝边在 $10h$ 的外接方片。取 $D_a$ 在 $B$ 一侧，靠缝切点在 $7h$，半径 $a=C R^2/h$，$C$ 大固定。则包含 $B_1$，$d=h/10$ 时扩大盘仍不出原侧。于是令 $J=R/h$，
$$
 \|\omega_Z-\omega\|_{(\mathcal A\vee\mathcal D(B))_*}
     \le C\left[\epsilon+J^2 v+Jv^{p-1}
                         +(J/v)(Ehv)^{-\delta}\right],\qquad v=t/h ,
                                                                    \tag{2}
$$
只要求 $v$ 充分小，$J^2v$ 充分小，$Jv^{p-1}\le1,\ Ehv>1$。两边可交换。可取任意被覆盖的片及其子代数。

特别若 $E=N^\nu,\ \epsilon\le N^{-\nu}$，固定 $\nu>0$，则存在共同 $b_*,c_*>0$，对 $h\ge N^{-b_*},\ R/h\le N^{b_*}$，有
$$
                   \boxed{\quad
      \|\omega_Z-\omega\|_{(\mathcal A\vee\mathcal D(B))_*}
                               \le C N^{-c_*} .
                         \quad}                                     \tag{3}
$$
先使 $v=N^{-b}$，$b$ 充分小使 $(1+\delta)b<\nu\delta/2$，再取 $b_*$ 充分小。$c_*$ 可与以后继续减小的 $b_*$ 无关。代入增长能带稿时允许先减小共同 $\nu$。与该稿 (4) 的费用不同，(3) 允许两区域之比为 $N$ 的严格正幂。

## 对重抽测试的适用范围

在去掉中心直条的有限环上，固定测试片 $U$ **严格位于一翼**，$E_0$ 为两翼记录。以 $Q=Q_{U,E_0}$ 记 [直缝稿](seam.md)的参考重抽。取同一翼内的局部缓冲参考 $Q_{U,O}$，用只读 $E_0$ 的乘子在两侧各乘一次给 $Q$。故 $Q$ 在 (3) 的混合代数内。参考密度的上盖可以随几何变化，实际 $Q$ 的算子范数只付一。跨缝的同时更新不能直接代入此语句，可先以[窄条 (3)–(4)](strip.md)或条件相关拆片。
