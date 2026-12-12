# 两位置的相对纵坐标不能共同逃逸后再贴合

固定一条实际磁切线，使用[两位置斜率 (1)–(4)](slope.md)、[多枚纵窗 (1)–(5)](multiple.md)、本端[两位置能量 (1)–(5)][boost]及 05 [平方根宽度 (1)–(3) 及末节][critical]的候选前提。本页不限制每个纵坐标各自在 $O(\tau)$ 内，只问它们的差。$\tau=\sqrt2\epsilon$，$b$ 及横向位置概率 $\lambda$ 取前稿约定。写真面位置 $Y_i=(x_i,y_i)$。

## 结论

令 $\psi$ 在物理能量 $A$ 的固定有界谱段，且 $b\le B$。取 $u=B_\epsilon^*\psi$，$v_i=D_{Y_i}u$，沿用本端的完整两位置能量测度
$$
   d\nu_\epsilon^\psi
       =\tau^2 E_\pi\!\left[
           \big(|D_{Y_2}v_1|^2+k(Y_1,Y_2)|v_1-v_2|^2\big)
                                             M(dY_1)M(dY_2)\right].
$$
取任意固定 $L,C_0<\infty$，$L>0$。有
$$
 \boxed{\begin{split}
 &\limsup_{\epsilon\downarrow0}
     \sup_{\operatorname{Lip}(r)\le C_0/\sqrt\tau}
      \nu_\epsilon^\psi\big\{
          |x_1-x_2-r(y_1,y_2)|\le L\tau
                           \big\}\\
 &\qquad\le
     \left\langle b\psi,\left(
          \sum_y p_y^2+
            C\min(1,LB)\sum_{y\ne z}p_y p_z
                             \right)b\psi\right\rangle,
               \qquad p_y=\lambda(\{y\}) .
 \end{split}}                                                       \tag{1}
$$
两份和只计位置原子，第二份按有序对。常数 $C$ 与两横位置的间距无关。右侧第二份还可删去给定横位置、外部能量和两枚能量之和后，第一枚能量位于条件奇异谱的部分。$r$ 可以是任意常数、任意仿射窗或随 $\epsilon$ 改动的上述实 Lipschitz 函数。

特别若 $\lambda$ 在所取输入上几乎必然无原子，则左侧为零。这比每个固定倍窄带的单位置质量趋零多排除了一种可能，即两个纵坐标同向跑到无穷大但相对距离仍为 $O(\tau)$。另一方面，[平方根宽度][critical]给 $x_i/\sqrt\tau\to0$，两者可以同时成立。若去掉上确界中随 $\epsilon$ 增大的 Lipschitz 上盖、只取固定上盖，证明不需要平方根宽度，只用 $x_i\to0$。

## 相对坐标的测度

先在横位置互异的开集 $O_2$ 上工作。取任意一列满足所述上盖的 $r_\epsilon$，令
$$
                  s=(x_1-x_2-r_\epsilon(y_1,y_2))/\tau .
$$
取原始纵向截断 $\chi(x_1)\chi(x_2)$，$0\le\chi\le1$，$\chi$ 光滑紧支且在原点附近为一。对 $F\in C_c(\mathbb R\times O_2)$ 及 $\phi$ 在[多位置稿](multiple.md)的 $\mathcal H_{\rm c}$ 内，考虑
$$
        E_\pi\!\int \chi(x_1)\chi(x_2) F(s,y_1,y_2)
                       |Z_2\phi|^2 M(dY_1)M(dY_2),\qquad
     Z_2\phi=\tau C_{12}(B_\epsilon^* b^{-1}\phi).
$$
按该稿 (1) 的局部有界性取共同子列，得正算子值测度 $R(ds,dy_1,dy_2)$，横边际受 $\mathbf1_{O_2}\lambda^{\otimes2}$ 上盖。极限与原始纵向截断无关，因 $x_i\to0$。同理，若任一 $x_i/\sqrt\tau$ 离零固定正距，紧横片且互离时该部分的质量趋零。确实本端[两位置 (2)–(3)][boost]在互离紧片上两份正测度之差的变差趋零。具体用 $|c_H|^2\lesssim k$ 和该稿 (4) 的误差上盖对 $|C_{12}|^2$ 与 $|D_{Y_2}v_1|^2$ 的差作 Cauchy，第二份跳项在互离片上的质量也趋零。完整测度有 [05 变窄两位置 (4)][vary] 在[平方根宽度末节][critical]给出的收缩。

由[多位置稿 (2)–(3)](multiple.md)的同一证明，$R(F)$ 与横向投影外的全部光向能量交换。因为该证明只把 $F$ 当成一枚有固定紧支、上确界一致的旧位置测试，从未要求两个纵坐标的测试相互独立。把 $R$ 提升至 $\mathcal K_2$，记为 $\widetilde R$，则它与 $y_1,y_2$ 及外部能量测度 $\eta_y$ 的读数强交换。

## 斜率位移

同时沿物理 $x$ 平移两位置 $\tau t$，$s$ 不变，原始纵向截断的误差一致趋零。故 $\widetilde R$ 还与总能量 $b$ 强交换。将原面按[斜率稿 (3)](slope.md)转过 $-\tau l$，有
$$
      s'=s+l(y_1-y_2)+o(1)
$$
在所测紧片按这些二次测度依测度成立。确实转动产生的 $y_i$ 改变量至多 $C_l(\tau|x_i|+\tau^2|y_i|)$，所以 $r_\epsilon$ 对 $s$ 的贡献差至多
$$
       C_{l,C_0}\sum_i (|x_i|/\sqrt\tau+\sqrt\tau|y_i|).
$$
此量依测度趋零，$F$ 可用一致连续性和有界性。逆变换时相同，涉及的较大紧片仍互离。转动后的输入在原带稍扩大后强收敛，由[斜率稿](slope.md)的共轭计算。故位移 $l(y_1-y_2)$ 由 $e^{il bY}$ 实现，$bY=\int z b\lambda(dz)$。

写 $e_i=b\lambda(\{y_i\})$。从生成元中减去外部一阶矩，再减去 $y_2$ 乘内侧总量 $b-\eta_y(\mathbb R)$，余下 $(y_1-y_2)e_1$。减去的算子均与 $\widetilde R$ 谱交换。按 $y_1,y_2$ 分片取 $l=t/(y_1-y_2)$，由[斜率稿 (3) 后](slope.md)的有界指数逼近即得
$$
          \widetilde R(K+t)=
                e^{it e_1}\widetilde R(K)e^{-it e_1}
            =e^{-it e_2}\widetilde R(K)e^{it e_2}.                 \tag{2}
$$
因此可把[条件能量谱 (1)–(3)](conditional.md)的 $\gamma$ 取成 $(y_1,y_2,\eta_y,b)$，$e$ 取成 $e_1$。若 $e_1=0$ 或 $e_2=0$，(2) 的有限平移不变测度为零。给定上述外部资料时，$e_1$ 与 $e_2$ 的和固定，故一枚能量的条件密度判据和另一枚等价。

## 还原完整两位置测度

先限横位置在互离紧片上，$s$ 取覆盖 $[-L,L]$ 的连续上盖。若用 $b\le B$ 的输入，(2) 给此纵窗上盖 $C\min(1,LB)$ 乘两枚标签都为位置原子的质量。再用 $\phi=b\psi$ 得到 (1) 的互离部分，小 $b$ 截断按[精确律末节](law.md)去掉。完整测度中的跳项和 $C_{12}$ 的替换同前。对任意固定原坐标间隙可按连续窗分割求和，再穷尽 $O_2$。这些估计对任意所选 $r_\epsilon$ 都适用。

最后用本端[两位置 (2)][boost]的完整有限测度弱极限。任取小 $\delta>0$，$|y_1-y_2|\le\delta$ 部分先只用整份正质量上盖，按闭集上界、再令 $\delta\downarrow0$，至多留下 $\langle b\psi,(\sum_y p_y^2)b\psi\rangle$。截到大紧集外的误差由紧性支付。这就得到 (1)。这里没有将原来的正跳项单独断言为同位置原子。

[boost]: ../mirror/boost.md
[critical]: ../../20261211-ising-c4-05/evolution/critical.md
[vary]: ../../20261211-ising-c4-05/action/vary.md
