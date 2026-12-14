# 两个远隔的实际键与一次二值条件互信息

采用[同壳远键 (1)–(8)](far.md)及其候选前提。不插入外场，不改变自旋律。这里给两项普通的 Shannon 互信息实验。第一项在每个有限尺度都是非负的条件互信息，可用来避开两个很小的数相减。对数均为自然对数。

## 1　用乘积遮住单端信息

给定一份自旋样本，中心在 $\pm e_1,\pm e_2$ 四个方向中均匀抽一个邻点。取中心与邻点的自旋积，第一轴照录，第二轴反号，所得一位记为 $A$。在 $\pm M e_3$ 中等概率抽一处，同法独立抽邻点，得 $B$。所有抽签均独立于自旋。只公布最终的位，不公布选中的位置。仍以 $Z$ 表半径 $N$ 的完整格壳，$M>N+10$。两位都是公平的，给定 $Z$ 后独立，且
$$
 x(Z)=E[A\mid Z]=Y_N/2,\qquad
 y(Z)=E[B\mid Z]=H_{N,M}/2,\qquad
                  \rho=E[AB]=C_3(M)/4 .
$$
取两份独立样本，另取独立公平位 $C$。若 $C=1$，公布 $W=A_1B_2$，若 $C=-1$，公布 $W=A_2 B_1$。给定两张壳只读乘积 $W$，测
$$
                 J_{N,M}=I(C;W\mid Z_1,Z_2).
$$
它等于能从这一个乘积中再辨认出多少关于抽签 $C$ 的信息。单独看两壳、或单独看 $W$，均不提供关于 $C$ 的信息。

设 $\psi(x)=((1+x)\log(1+x)+(1-x)\log(1-x))/2$。写 $s=x(Z_1)y(Z_2),\ t=x(Z_2)y(Z_1)$。则
$$
 \begin{aligned}
  J_{N,M}&=E\left[\frac{\psi(s)+\psi(t)}2-\psi\left(\frac{s+t}2\right)\right],\\
  E[(s-t)^2]&=2\rho^2\mathcal D_{N,M},\qquad I(A;B)=\psi(\rho) .
 \end{aligned}                                                       \tag{1}
$$
因 $\psi''(x)=(1-x^2)^{-1}$，若 $a=\max(\|s\|_\infty,\|t\|_\infty)<1$，则
$$
 \boxed{\qquad
   \frac{\rho^2}4\mathcal D_{N,M}
       \le J_{N,M}\le
   \frac{\rho^2}{4(1-a^2)}\mathcal D_{N,M} .
       \qquad}                                                       \tag{2}
$$
这是真实有限调节下的正性。取等 $J_{N,M}=0$ 精确要求两个条件均值成比例，假定 $\rho\ne0$。

沿 $M_N/N\to\infty$，$a\to0$。例如[原格剪切](../../20261213-single-source-dynamics/work/shear.md)的 (2) 先给 $O(N^{-3})$ 的较小内盒外预测二次界，再过一圈固定比有界密度核，得 $Y_N$ 的同阶上确界。对远点同样处理，壳在离远点距离至少 $M_N/2$ 的区域，故 $\|H_{N,M_N}\|_\infty\le C M_N^{-3}$。由 (2) 和[同壳远键](far.md)可知，对每条实际格列 $X_N\to X$，
$$
 \boxed{\quad
   \frac{2J_{N,M_N}}{I(A;B)}
       \longrightarrow \mathcal D(X)\ge0,\qquad
   \mathcal D(X)=0\ \Longleftrightarrow\ X\text{ 伸缩固定} .
 \quad}                                                             \tag{3}
$$
$C_3(M)\asymp M^{-6}$，所以固定取 $M=N^2$，原格 $J_{N,N^2}=o(N^{-24})$ 便等价于 C。现有上盖是 $O(N^{-24})$。小量条件并非由固定场有限格距下的严格零推出，固定点抵消发生在 (3) 的连续极限。

## 2　单份样本

还可只用 $A,Z,B$ 的三个普通互信息。对一般以二值公平端点构成的 Markov 链 $A,Z,B$，
$$
           I(A;B)\le 2 I(A;Z) I(Z;B) .                             \tag{4}
$$
的确，$I(A;Z)=E\psi(x)\ge\psi(\sqrt{E x^2})$，因为 $\psi$ 的偶幂级数系数全正。另一端同理。Cauchy 给 $|\rho|\le\sqrt{E x^2 E y^2}$。在 $[0,1]$ 上 $2\psi(v)/v^2$ 从一递增，故 $2\psi(v)\psi(w)\ge\psi(vw)$，合用即得。对上节的真格实验，小信号的一致展开给
$$
          \frac{2 I(A;Z)I(Z;B)}{I(A;B)}-1
                     \longrightarrow\mathcal D(X) .               \tag{5}
$$
两种读法比较的是同一中心键差信号沿两段被读出和直接传到底的效率。普通数据处理只给每段的上盖。这里的未决问题是实际临界原格在 (4) 中能否渐近取等。
