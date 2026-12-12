# 二次位置底态随实际切线强连续

本页在 c4-07 [二次位置核验](../../../20261211-ising-c4-07-radial-comparison/review-heat/README.md)的工作稿前提下，处理该页末节所列的跨切线问题。使用其中[时钟 (1)–(5) 及末节](../../../20261211-ising-c4-07-radial-comparison/review-heat/clock.md)、[谱下盖 (3)](../../../20261211-ising-c4-07-radial-comparison/review-heat/gap.md)、[严格隙 (1)–(2)](../../../20261211-ising-c4-07-radial-comparison/review-heat/strict.md)、[首态 (1)–(4)](../../../20261211-ising-c4-07-radial-comparison/review-heat/ground.md)、[高矩 (1) 及末节](../../../20261211-ising-c4-07-radial-comparison/review-heat/moment.md)，并用本组[记录平均 (1)–(6)](record.md)及所引候选输入。下文不以该端对固定切线的[单重稿](../../../20261211-ising-c4-07-radial-comparison/review-heat/simple.md)为前提。

## 结论

在真实面磁迹上写
$$
   \rho(y)=1+|y|^2,\qquad B=D^*\rho D,\qquad
   \lambda=\inf\operatorname{spec}(B|_{1^\perp}).
$$
$B$ 用整个有限能域。$h=u_H$ 为固定原点标准正磁窗的预测。$P_\lambda$ 为 $B$ 在 $\lambda$ 的谱投影。则

* 对一列可变的实际切线 $X_n$，若 $a_n,b_n$ 为两份中心化单位向量，$D a_n,D b_n\ge0$，两列平方分别一致可积，且 $\|(B_n-\lambda_n)a_n\|_2+\|(B_n-\lambda_n)b_n\|_2\to0$，就有
  $$
               \boxed{\qquad
              \|a_n-b_n\|_2+\| B_n(a_n-b_n)\|_2\to0 .
                       \qquad}                                      \tag{1}
  $$
* $P_\lambda$ 秩一。令 $g_X=P_\lambda h/\|P_\lambda h\|$，则 $D g_X\ge0$。令
  $$
         v_{X,t}= e^{t\lambda_X}e^{-t B_X}h_X.
  $$
  有
  $$
      \boxed{\quad
       \sup_X\big(\|v_{X,t}-P_{\lambda_X}h_X\|_2+
                    \|B_X(v_{X,t}-P_{\lambda_X}h_X)\|_2\big)
                               \longrightarrow0\qquad(t\to\infty).
         \quad}                                                     \tag{2}
  $$
* 若 $X_n\to X$ 是实际切线的收敛，则 $\lambda_{X_n}\to\lambda_X$，并且
  $$
            \boxed{\qquad g_{X_n}\longrightarrow g_X
                  \quad\text{强收敛},\qquad
            P_{\lambda_{X_n}} F_n\longrightarrow P_{\lambda_X}F
                         \quad(F_n\to F\text{ 强收敛}).\qquad}         \tag{3}
  $$
  强收敛按[原格与面片的约定](../../fk/subplane.md)，即用共同的有界连续面柱逼近并取二次误差。式 (2) 未给相对下一段谱的统一正距离。

## 从梯度的一次小量恢复标量

先写出[首态稿末节](../../../20261211-ising-c4-07-radial-comparison/review-heat/ground.md)中一段可单独使用的论证。若中心化 $u_n$ 有一致的 $B_n$ 型范数上盖，$|u_n|^2$ 一致可积，且对每个固定紧片 $Q$ 有
$$
                \int_{y\in Q}|D u_n|d\mu_n\to0 ,
$$
则
$$
                          \|u_n\|_2\to0 .                            \tag{4}
$$
无须 $D u_n$ 定号。固定 $k$，将 $u_n$ 截于 $[-k,k]$ 后中心化成 $z_n$。由链式法则，$|D z_n|\le |D u_n|$。写 $P_t=e^{-tA}$，则
$$
             \|z_n\|_2^2=\int_0^\infty \langle D z_n,D P_t z_n\rangle\,dt .
$$
零至 $t_0$ 的费用至多 $C t_0$，因法向能量一致有界。$T$ 至无穷的费用为 $\langle z_n,P_T z_n\rangle$，一致趋零。具体把梯度按平移搬到同一位置后作酉 Fourier 变换，得 $\Phi_n$。$B_n$ 型上盖即 $\Phi_n$ 的 $H^1(\mathbb R^2)$ 上盖，点值为 Hilbert 向量。由正能谱锥 $A\ge |\mathbf P|$ 与梯度交织，$z_n$ 在 $A\le\eta$ 的谱质量至多
$$
           \int_{|p|\le\eta}|p|^{-1}\|\Phi_n(p)\|^2d^2p
                             \le C\eta^{1/2}.
$$
末步用 $\|\Phi_n(\cdot)\|$ 的 $H^1$ 至 $L^8$ 嵌入和 Hölder。其余谱在 $T$ 后至多 $C e^{-T\eta}$。这里无常数项，物理半群的常数核来自混合。

在 $[t_0,T]$ 先删去半径 $R$ 外位置，按 $\|\mathbf1_{|y|>R}D z_n\|\le C/R$ 及 Cauchy，误差 $\le C T/R$。剩余区由[严格隙 (2) 后的有号版本](../../../20261211-ising-c4-07-radial-comparison/review-heat/strict.md)有 $|D P_t z_n|\le C_{k,t_0,T,R}$，该处参考可以在固定紧几何内作清洁 Harnack 比较。因此用假设的局部一次收敛，得每个截断的二次范数趋零。由原平方的一致可积送 $k\to\infty$，证 (4)。这一步避开了把标记梯度平方的一致可积性作为前提。

## 两个近本征方向

按[记录平均 (5)–(6)](record.md)，用 $a_n'=e^{-B_n}a_n$、$b_n'=e^{-B_n}b_n$，省略 $n$ 写
$$
               G=D(a'+b'),\qquad V=D(a'-b'),\qquad r=V/G .
$$
$G\ge0, |V|\le G$。$a'-e^{-\lambda}a$ 及 $b'-e^{-\lambda} b$ 在 $B$ 的型范数趋零，因 $\lambda$ 在固定正紧段，且 $\sqrt{1+x}|e^{-x}-e^{-\lambda}|\le C|x-\lambda|$。特别 $|a'|^2,|b'|^2$ 一致可积。

对慢降的 $\delta_n$，$l_{\delta_n}(G_n)$ 和 $l_{\delta_n}(G_n) r_n$ 在 $L^2(\rho\mu_n)$ 各自逼近确定数 $s_n,t_n$。在任意子列中取进一步子列使这两个数收敛到 $s,t$。必有 $s=1$。否则对每个固定 $c>0$，$l_{\delta_n}(x)$ 在 $x\ge c$ 一致趋于一，故 $\int\mathbf1_{G_n\ge c}\rho\,d\mu_n\to0$。$G_n$ 的 $\rho$ 加权二次范数一致有界，$\int\rho d\mu_n$ 也一致有界。由 $0\le D a_n'\le G_n$ 得 $D a_n'$ 局部一次趋零，与 (4) 及 $\|a_n'\|_2=e^{-\lambda_n}+o(1)$ 矛盾。

因 $|r_n|\le1$，就有 $r_n-t\to0$ 于 $L^2(\rho\mu_n)$。于是
$$
       D\big((1-t)a_n'-(1+t)b_n'\big)=G_n(r_n-t)
                                 \longrightarrow0
                         \quad\text{于 }L^1(\rho\mu_n).
$$
再次使用 (4)，得标量组合二次趋零。两列二次范数之差趋零且都一致离零，故 $1-t=1+t$，即 $t=0$。任意子列都如此，得到 $\|a_n-b_n\|_2\to0$。作用 $B_n$ 后再用两份本征余量即证 (1)。

## 单重和统一长时极限

由上游[首态 (1)](../../../20261211-ising-c4-07-radial-comparison/review-heat/ground.md)，$1+\epsilon\le\lambda_X\le C$，$\|P_\lambda h\|\ge c>0$ 一致成立。对任一可由一致有界递增原格面读数强逼近的读数 $F$，$e^{-sB}(F-E F)$ 仍在该递增类，梯度非负，见[严格隙稿](../../../20261211-ising-c4-07-radial-comparison/review-heat/strict.md)。由谱定理，$e^{s\lambda} e^{-sB}(F-E F)$ 在 $B$ 型中趋于 $P_\lambda F$，故这些投影梯度非负。若非零，归一化后可以在固定切线上用 (1) 比较任意两份，因固定变量的平方自动一致可积。因此所有非零投影在同一正射线上。递增类线性张成稠密，故 $P_\lambda$ 秩一。

对任一列 $X_n$ 和 $t_n\to\infty$，取 $a_n=g_{X_n}$，$b_n=v_{X_n,t_n}/\|v_{X_n,t_n}\|_2$。前者平方一致可积由[高矩 (1)](../../../20261211-ising-c4-07-radial-comparison/review-heat/moment.md)，后者是递增类的有界中心化单位向量，各自的上确界可依赖 $n$。因为 $\|v_{X_n,t_n}\|_2\ge c$，
$$
             \|(B_n-\lambda_n)b_n\|_2
                \le C\sup_{x\ge0}x e^{-t_n x}\le C'/t_n.
$$
故后者平方由[高矩稿末节](../../../20261211-ising-c4-07-radial-comparison/review-heat/moment.md)一致可积。用 (1) 得两者二次距离趋零。又
$$
           \langle g_{X_n},v_{X_n,t_n}\rangle=\|P_{\lambda_n}h_{X_n}\|_2 .
$$
遂有 $\|v_{X_n,t_n}\|_2-\|P_{\lambda_n}h_{X_n}\|_2\to0$。归一化还原即得 (2)，使用上面的余量上盖处理算子像。

## 跨切线的收敛次序

先固定 $t>0$。由[时钟稿末节](../../../20261211-ising-c4-07-radial-comparison/review-heat/clock.md)，$e^{-tB}$ 在实际切线之间强连续。具体取共同的原格速度 $\gamma_* R[1+(|i|/R)^2]/2$，在有界面柱上先在固定环内比较，再撤内外填充。其强极限适用于实现任何给定切线的原格序列。若沿 $X_n\to X$ 有强连续性失败，对每个 $X_n$ 选其实现列中足够后的一项，同时逼近前 $n$ 个面柱配对、相应像的二次范数和界定切线收敛的前 $n$ 个测试。对角列仍实现 $X$，与同一原格强极限矛盾。$h_X$ 也在此意义下强连续，用清洁窗上的有界预测或磁窗有界截断和[锐面预测强收敛](../../fk/sharp.md)。由压缩性可代入随切线强收敛的输入。

由上游[首态稿末节](../../../20261211-ising-c4-07-radial-comparison/review-heat/ground.md)，$-t^{-1}\log\langle h,e^{-tB}h\rangle$ 以一致 $O(1/t)$ 误差恢复 $\lambda_X$。于是 $\lambda_X$ 连续，固定 $t$ 时 $v_{X,t}$ 强连续。用 (2) 送 $t\to\infty$，得 $P_\lambda h$ 强连续。范数一致离零，归一化即有 $g_X$ 的强连续性。一般投影用秩一公式即证 (3)。

这里的统一极限只用递增近本征方向的一致可积性。没有由此断言任意有号近本征列也有相同性质，更没有用本页结论识别不同切线的整体场律。
