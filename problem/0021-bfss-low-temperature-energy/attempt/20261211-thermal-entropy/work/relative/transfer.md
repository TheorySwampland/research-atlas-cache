# 用第二个跨块变量消去表示

沿用[尺度约定](scale.md)、[相位与好支](phase.md)。假定起初的环境态 $\rho$ 已按 $U(p)$ 共轭平均，满足
$$
 \langle H_{p,m}^{\rm amb}\rangle_\rho\le C_0 p^2,\qquad
 \langle\mathcal C_p\rangle_\rho\le C_0\theta p^3.
\tag{1}
$$
平均不改变两项，熵不减。本节在好支 $\sigma_g$ 上附加第二个 $p\times q$ 复矩阵 $Z_3$，构造一组带离散标签的波函数 $f(C,Z_2,Z_3)$。输出联合 $U(p)$ 不变，两个跨块变量的共同右标量作用也平凡。**第一组变量 $C$ 保留原物理费米子。** 两个额外变量分别占用目标秩中的真实法向自由度，具体见[嵌入](lift.md)。

以下 $\mathbb E$ 对标准波函数 $\varphi$ 的模方作积分。记 $Z=Z_3$。导数平方按实正交方向求和，所有波函数范数平方在混态中按谱权求平均。用
$$
 \gamma=s^{-346}/2,\quad k=\lceil 200\gamma^{-1}\log(e/\theta)\rceil,
 \quad d=2k=O(s^{347}).
$$

## 随机压缩

记 $\Phi_C$ 为前文定义 $g$ 所用的共轭平均，$U$ 是其随机酉，取值表至多 37 项，$U_w=U_d\cdots U_1$。对 $g(C)\ge\gamma$ 定义
$$
 (W v)_w=\sqrt{\pi_w/b}\, Z^* U_w v,\qquad
 P=ZZ^*/b,\qquad G=W^*W=\Phi_C^d(P).
$$
这里 $\pi_w$ 是字概率，$W$ 映入固定空间 $\mathbb C^M$，$M=q\,37^d$。对任一单位向量 $v$，$\Phi_C^k(vv^*)$ 算符范数至多 $p^{-1}+e^{-k\gamma}$，迹等于一。故按[指数变量和球面网](scale.md)的证明，对所有充分大的 $p$，一致地有
$$
 \Pr_Z\{\|\Phi_C^k(P)-I\|>\theta^4
             \text{ 或 }\|Z\|>C_1\}\le e^{-c_\theta p}.
\tag{2}
$$
取两条件的实 Lipschitz 截断乘积 $\chi$，在所述好集上为一，超出两倍阈值为零。记 $r(C,Z)=\chi(C,Z)/\sqrt{\mathbb E_Z\chi^2}$。有 $\mathbb E_Z r^2=1$、$0\le r\le\sqrt2$。$r$ 的全梯度范数一致为 $O_\theta(1)$，不含 $p$。事实上矩阵有界化后酉字母的算符范数变化至多 HS 输入变化的常数倍。$\|Z\|\le2C_1$ 时，$\Phi_C^k(P)$ 的变化率至多 $C(k+1)/b$。超出该区间分子为零，分母的微分也只需在此区间积分。支撑上有 $\|G-I\|\le 2\theta^4$，因为后半平均保序且保持单位。置
$$
 V=W G^{-1/2},\qquad
 V^*V=I,\qquad V(g Cg^*,g Z)=V(C,Z)g^*,\quad g\in U(p).
\tag{3}
$$
截断和分母均在该作用下不变。所有乘积只需在支撑的开邻域中定义，再在外部延零。标量相位 $Z\mapsto zZ$ 使 $V\mapsto\bar z V$。

## 切向微分

对 $(C,Z)$ 的单位实 HS 变化写 $R=W^*\dot W$。以 $A_0=A-\operatorname{Tr}(A)I/p$ 表示去迹。支撑上有
$$
 \|R\|_2\le C d/b,\qquad
 \|R_0\|_2\le C d,\qquad
 \|(V^*\dot V)_0\|_2\le C d .
\tag{4}
$$
先考察微分作用于从右数第 $j$ 个酉因子的部分。它等于
$$
 \Phi_C^{j-1}\mathbb E_U\bigl[U^*\Phi_C^{d-j}(P)\dot U\bigr].
$$
当 $j\le k$ 时，$\|\Phi_C^{d-j} P\|\le2$ 且 $\|\dot U\|_2\le C$，每项 HS 至多常数。否则只用 $\|P\|\le C/b$，对无迹部分可再乘 $e^{-\gamma k}$。微分作用于 $Z$ 的项是 $\Phi_C^d(Z\dot Z^*/b)$，同样满足后一种界。这给 (4) 前两式。由于 $\dot G=R+R^*$，在单位附近对 $G^{-1/2}$ 展开幂级数得到
$$
 \| V^*\dot V-(R-R^*)/2\|_2
 \le C\|G-I\|\,\|R\|_2.
$$
所以 (4) 成立。忽略标量部分的理由是下文的正负指标总数完全相等。

## 垂直于像的微分

对不依赖 $Z$ 的任一向量 $v$，有
$$
 \mathbb E_Z\,r^2 \sum_\alpha
   \|(I-VV^*)\partial_\alpha V\,v\|^2
 \le C p d^2\|v\|^2 .
\tag{5}
$$
$\alpha$ 遍历 $(C,Z)$ 的实正交方向。先把被微分的 $V$ 改为 $W$ 并忽略正交投影和有界的 $r^2$。微分字母时由 $\mathbb E ZZ^*=bI$ 得到未压缩的酉字导数平方和。各个字母是 Hermitian 指数，前置的竖排有界化导数为 HS 收缩，由自伴膨胀和一阶差商得出。于是各字母的导数平方和至多 $Cp I$，可先对全 Hermitian 基利用 $\sum_\alpha t_\alpha^2=pI$，再用正算符比较。对每个插入点左右乘固定酉，求和取三角界为 $Cpd^2 I$。微分 $Z$ 时用 $\sum_\alpha\|(\partial_\alpha Z)^*u\|^2=2q\|u\|^2$，代价 $2p I$。在支撑上若不对 $Z$ 平均，两种微分合计的粗界为 $Cpd^2 I/b$。实际垂直微分为 $(I-VV^*)\partial W\, G^{-1/2}$，将 $G^{-1/2}=I+O(\theta^4)$ 代入。主项用平均界，余项用粗界，证得 (5)。

## 交织与能量

$\sigma_g$ 与联合色群对易，而且中心作用平凡。后者指其支撑上的表示。初态的 $Z_2$ 是径向高斯，[相位](phase.md)中 $Z_2$ 的标量相位在两侧消去。把每个最高权 $\lambda$ 的分量写为重数态乘载体的最大混态。把重数空间等距写成
$$
 (\mathscr H(C,Z_2)\otimes V_\lambda^*)^{U(p)} .
$$
具体地对等距交织 $T$ 取 $(\dim V_\lambda)^{-1/2}\sum_i T e_i\otimes \bar e_i$。在任何对 $C,Z_2$ 的位置乘法和物理算符上，取外指标迹都精确恢复原有载体混态。故梯度平方和、任意位置边缘及费米势平均都保留。

令 $j=j_\lambda=\tfrac12\|\lambda\|_1$。把 $V_\lambda^*$ 等距嵌入
$$
 S_\mu(\mathbb C^p)\otimes S_\nu(\overline{\mathbb C^p})
 \ \subset\ (\mathbb C^p)^{\otimes j}\otimes
                 (\overline{\mathbb C^p})^{\otimes j},
$$
其中 $\mu,\nu$ 是该对偶权的正、负两部分配分，各取一份 Schur 模。两最高权相加即为目标权，最高向量张量产生所需子模。以 $V$ 作用在每个正指标、$\bar V$ 作用在每个负指标，记合成为 $J_\lambda$。再乘 $\varphi(Z)r(C,Z)$。对每个 $C,Z_2$，连同 $Z$ 的积分这是等距，且 $J_\lambda$ 的外指标在 $U(p)$ 下已完全不变，故每个输出分量是联合不变态。$Z_3$ 的独立标量相位也消去。

对任一原指标向量 $v$，由 (4)、(5) 有
$$
 \mathbb E_Z r^2 \sum_\alpha\|\partial_\alpha J_\lambda v\|^2
 \le C d^2 (p j+\mathcal C_\lambda)\|v\|^2.
\tag{6}
$$
垂直部分在不同因子上的像互相正交，因为另一项在该因子上落回 $V$ 或 $\bar V$ 的像，故 (5) 仅乘 $2j$。切向部分恰是李代数总作用 $d\lambda^*(V^*\partial V)$，其标量部分为零。由 (4) 将微分视为实 HS 空间到 $\mathfrak{su}(p)$ 的线性映射，与其转置的乘积至多 $Cd^2 I$，再按正二次型与表示的 Casimir 比较即可。这里不需要截去高权。若 $\lambda$ 正负权各占 $a,c$ 行，
$$
 \mathcal C_\lambda=\sum_i\lambda_i^2+\sum_i(p+1-2i)\lambda_i
 \ge (2p-a-c) j\ge p j,
$$
第二项用正负两串的有序性。

按标签求和，(6) 的代价至多 $C d^2\theta p^3$。$r$ 的梯度另花 $O_\theta(1)$，$\varphi$ 的梯度花 $O(bp^3)$。原 $C$ 的梯度范数为 $O(p^{3/2})$，所以交叉项使 $p$ 块能量的增量至多 $C p^2(d\sqrt\theta+d^2\theta)+o_p(p^2)$。$Z_2$ 的微分完全保留，$Z_3$ 导数没有与原函数的交叉项。记此时带标签的密度为 $\omega$，得
$$
 \begin{aligned}
 \langle H_{p,m}^{\rm amb}\rangle_\omega
   &\le\langle H_{p,m}^{\rm amb}\rangle_\rho
       +o_\theta(p^2)+o_p(p^2),\\
 p^{-3}\!\sum_{i=2,3}\|\nabla_{Z_i} f\|^2
   &\le C(\theta d^2+s^2t^2)+o_p(1).
 \end{aligned}
\tag{7}
$$
这里和下文 $o_\theta(p^a)+o_p(p^a)$ 表示除以 $p^a$ 后，先取 $p\to\infty$ 上极限再令 $\theta\downarrow0$ 得零。第一行只含 $C$ 的物理能量。对未初始共轭平均的输入，$\rho$ 应先替换成其色平均。

## 标签熵

只把 $\lambda$ 作为经典标签，其余外指标保留为量子张量。除去载体的熵损失为平均 $\log\dim V_\lambda$。若最后丢弃整个标签系统，损失至多其熵，故需同时估计
$$
 H(\lambda)+\mathbb E\log\dim V_\lambda+
     \mathbb E\log\big(\dim S_\mu(\mathbb C^M)
                          \dim S_\nu(\mathbb C^M)\big).
\tag{8}
$$
根据 Schur–Weyl 对偶，将 $(\mathbb C^p\otimes\mathbb C^M)^{\otimes j}$ 中同时置换不变部分分解，得每个 $\ell(\mu)\le p$ 的
$$
 \dim S_\mu(\mathbb C^M)\le
 \dim\operatorname{Sym}^j(\mathbb C^p\otimes\mathbb C^M)
 =\binom{pM+j-1}{j}.
$$
因为配对的 $S_\mu(\mathbb C^p)$ 至少一维。载体的两个因子可用 $M=p$。给定 $j$ 的权数至多 $\binom{p+j-1}{j}^2$，$j$ 自身的离散熵至多 $\log(e(1+\mathbb E j))$，由几何分布得出。用 $\log\binom{a+j-1}j\le j\log(e(1+a/j))$ 的右端关于 $j$ 的凹性和 $\mathbb E j\le C\theta p^2$，得到 (8) 至多
$$
 C\theta p^2 (1+|\log\theta|+d)+O(\log(ep)).
\tag{9}
$$
该界按相对上常数有界的子分布也成立。特别是在后续截断成功率至少 $1/2$ 时，可对截断后标签再直接应用，因为 $\mathbb E j$ 至多加倍。

## 后续几何所需的概率

若 $\mu_X$ 是初始色平均后的 $X$ 边缘，$\nu$ 是单个 $p\times q$ 矩阵的标准高斯概率，则
$$
  d\mu^\omega_{X,Z_2,Z_3}
 \le 4\, d\mu_X\,d\nu(Z_2)\,d\nu(Z_3).
\tag{10}
$$
这是先由 (3) 的等距和 $r^2\le2$ 去掉 $Z_3$ 的条件权，再去掉好支截断和至多二倍的归一化，最后对 $Y$ 积分使用[相位前后的边缘恒等式](phase.md)。这里只对前三个 $X$ 断言独立高斯支配。在给定全部九个矩阵时，$Z_2$ 的条件律可能不同。
