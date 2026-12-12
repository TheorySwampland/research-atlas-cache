# 从两种短键模板恢复一份固定原格迹

Lacia，`ising-trace`。取题定最近邻、单位耦合、零场、精确临界、无限体积自由 Ising 态。本稿给[单元面函数](plane.md)的另一种做法。这里只把**二次自旋多项式**条件到面上，所得固定面函数的全部平移二点是原格四自旋相关的显式收敛级数。单位也只用二点、四点。用到[固定稿 (4),(10)](fixed.md)、[定标稿 (1)–(4)](calibrate.md)、[面元稿 (2)–(3)](face.md)、[面条件独立](plane.md)与 `t16w` 的[核界 (1)][kernel]、[分离守恒][ward]。不调用[单元稿](cell.md)中的离散报告核逼近，只用该稿两端原格差分引理。仍依赖指定连续应力本身及双镜等上游手证。

## 两个已定标的模板

写 $x=(y,t)$，$t$ 沿第三轴。令
$$
 \begin{aligned}
    P_i(x)&=\tfrac12\sigma_x(\sigma_{x+e_i}+\sigma_{x-e_i}),\\
    D(x)&=P_3(x)-\tfrac12(P_1(x)+P_2(x)),\\
    F_a(x)&=\sigma_x\sigma_{x+e_a+e_3}
                          -\sigma_{x+e_a}\sigma_{x+e_3},\quad a=1,2 .
 \end{aligned}
$$
沿任一实际磁列 $X_R\Rightarrow X$，有下述分离极限
$$
        R^3D/L_D(R)\leadsto -\tfrac32 T^0_{33},\qquad
        R^3 F_a/L_F(R)\leadsto -T_{3a}.                             \tag{1}
$$
$L_D=L_*$ 用[定标稿 (1)](calibrate.md) 中的 $J_*$，$L_F$ 用同式中的 $F_a$ 代替 $J_*$、$H$ 换成 $(e_a e_3^\top+e_3 e_a^\top)/2$、$5/2$ 换成 $5/|H|^2=10$。用 $a=1$ 定标即可，第二项沿面换轴。最近格点作平方的起点、中心相差有界，不影响极限。由[面元稿 (3)](face.md) 和完全相同的 Haar 平均与两距离比较，两个单位最终严格为正、均缓变。令 $A$ 取上述模板和它们的反射，记 $L_A$ 为同类单位。

中心相距 $|x|\asymp S$ 时，任意两模板有各阶格点混合差分界
$$
          |\nabla^k E[A(0)A'(x)]|
                  \le C_k S^{-6-k} L_A(S)L_{A'}(S).                \tag{2}
$$
事实上先在两端投到半径 $c S$ 的互离小立方外，两次条件均值分别在自己的立方边界外一圈，二次范数至多 $C S^{-3} L_A(S)$，由 (1) 的外预测版本及紧性。取一条坐标轴和两条面对角线为格基，方向在 $x$ 上投影皆至少 $c'S$。平移预测时立方跟随，用[差分稿的反射传递及 Fourier 截断](cell.md)得 (2)。因而 (1) 对两模板自配对和混合配对的极限可带任意固定阶缩放差分，先取等度连续极限再按格点分部识别。单端配分离的单侧磁窗多项式时，沿面的差分可直接平移全部磁窗。

## 固定面函数

令 $\Pi=\{t=0\}$，$P$ 为平面转移。写
$$
         w_k^A(y)=E[A(y,k)\mid\sigma_\Pi],\qquad k\ge2 .
$$
和[面稿](plane.md)一样，$w_k^A$ 有连续版本。还有
$$
          \|w_k^A\|_\infty\le C k^{-3} L_A(k).
$$
将模板先投到半径 $k/8$ 的小立方外，再从该立方外圈到整面用[固定间隔的相对密度上盖][density]，只付第一次预测的二次范数。令 $\nabla_a w(y)=w(y+e_a)-w(y)$，定义
$$
    U_d=\frac{2 w_d^D(0)}{L_D(d)}
          -\frac3{L_F(d)}\sum_{a=1}^2\sum_{k\ge d}\nabla_a w_k^{F_a}(0).
                                                                       \tag{3}
$$
由缓变，和式在上确界绝对收敛，$\|U_d\|_\infty\lesssim d^{-2}$。由反射及 (2) 的二阶差分，$\|\nabla_a w_k^{F_a}\|_2\lesssim k^{-4}L_F(k)$，故 $\|U_d\|_2\lesssim d^{-3}$。缓变在此及以下只需
$$
       L_A(S)/L_A(d)\le C_\eta(S/d)^\eta\qquad(S\ge d\gg_\eta1)
$$
对每个固定 $\eta>0$，按二倍及剩余倍率拆开即可。

取整数 $m\ge5$，$Q(z)=1-(1-z)^m$，$B(z)=Q(z)-Q(z^2)=\sum_{l=1}^{2m} c_l z^l$，$C(z)=B(z)/z$。$d$ 只取从充分大 $d_0$ 起的二幂。定义
$$
   \boxed{\quad \Psi=\sum_d \psi_d,\qquad
                  \psi_d=C(P^d)U_d .\quad}                           \tag{4}
$$
和在上确界收敛，$\Psi$ 是与格距无关、连续有界、翻号偶且均值零的实面函数。对每一档的更直接公式为
$$
      \psi_d=\frac2{L_D(d)}\sum_l c_l w_{ld}^D
        -\frac3{L_F(d)}
           \sum_{a=1}^2\sum_l c_l\sum_{k=ld}^{2md-1}
                                    \nabla_a w_k^{F_a}.              \tag{5}
$$
由 $P^i w_k=w_{k+i}$ 和 $\sum c_l=0$，(3) 的无穷尾已在每档内部完全抵消。各 $w$ 默认在 $y=0$ 取值。

## 二点与磁矩

若 $\Psi_{y,n}$ 是平移后的同一面函数，则
$$
 \boxed{\begin{aligned}
           |E\Psi\Psi_{y,n}|&\le C(1+|y|+|n|)^{-6},\\
     R^6 E\Psi\Psi_{y,n}&=b_X\big(\sqrt{|y|^2+n^2}/R\big)+o(1)
            \qquad(X_R\Rightarrow X,\quad |y|+|n|\asymp R).
 \end{aligned}}                                                      \tag{6}
$$
包括纯切向。法向二点非负，且对任意固定光滑紧支磁窗组，若支撑全在 $\{t>\epsilon\}$ 或全在 $\{t<-\epsilon\}$，则
$$
       R^3 E\left[\Psi\prod_i X_R(h_i)\right]\longrightarrow
                      \left\langle\Theta(0)\prod_i X(h_i)\right\rangle .
                                                                       \tag{7}
$$

证明。取 $n\ge0$，记 $\theta$ 为反射 $t\mapsto-t$。把 (5) 中每一对 $w$ 按
$$
     E[w_k^A(0)\,(\tau_{y,n}w_l^{A'})(0)]
      =E\big[(\theta A(0,k))\,A'(y,n+l)\big]                        \tag{8}
$$
计算。这里 $\theta$ 反射整个模板，$\theta F_a(0,k)=-F_a(0,-k-1)$。公式来自两个平面外侧给定面后的条件独立，$n=0$ 同样成立。由 (2)，就算先展开 (5) 中的横差，只要各模板保持方向差的组合，每对档的绝对代价至多为 $C_\eta d e (1+|y|+n+d+e)^{-6+2\eta}$，用缓变及有限小格距下界即可，故给出前述四自旋相关级数。单独一个未经中心化的自旋积不作绝对求和。

令 $S=|y|+n+d+e$，对 $d,e$ 两档有更精确的界
$$
     |E\psi_d (\psi_e)_{y,n}|
             \le C_\eta S^{-6}(d/S)^{m-\eta}(e/S)^{m-\eta}.         \tag{9}
$$
在 $D$ 槽，$\sum_l c_l\tau_{ld}$ 为 $m$ 阶差分乘固定系数平移和，每个 $d$ 步差分为 $d$ 个单位差分之和。在 $F$ 槽，有限尾和的多项式为 $B(z^d)/(1-z)$，仍有 $m-1$ 阶 $d$ 步差分与一个长 $d$ 的求和，另有一次真正的横向差分。故两种槽各付 $O(d^m)$ 份 $m$ 阶差分，展开后全在 $d$ 到 $2md$ 的高度内，距离始终可比于 $S$。用 (2) 及缓变即得 (9)。取 $0<\eta<1$，两档几何求和给 (6) 第一式。若 $|y|+n\asymp R$，只保留 $2^{-K}R\le d,e\le2^K R$，乘 $R^6$ 后余项随 $K$ 一致趋零。

现在只传有限档。先对任意序列再取 $y/R,n/R$ 和各保留 $d/R$ 的极限。由 (1)–(2)，(5) 的正向模板在距离 $l d/R$ 处给
$$
          -3 T^0_{33}(y',l d/R)
             +3\sum_{a=1}^2\int_{l d/R}^{\infty}
                                  \partial_a T_{3a}(y',s)\,ds
                  =\Theta(y',l d/R) .                              \tag{10}
$$
这是指对相反侧分离测试的配对，$y'$ 表换元后的面坐标，整体还可平移到高度 $n/R$。积分到 $2md/R$ 后的共同尾在 $c_l$ 求和中为零，添加到无穷合法，因为[分离守恒][ward]使积分恰为下端的 $T_{33}$，上端由核衰减消失。若另一端也是这类积分，联合二阶导数尾由[分离核界][kernel]绝对可积。负侧反射使 $F_a$ 多一个负号，同时反向积分守恒也多一个负号。正好仍得 $\Theta$。这一步是选取 $2,-3$ 及前差分方向的原因。

因此 (8) 的两端只需各在 $g(t)=b_X(\sqrt{|y/R|^2+t^2})$ 上作 $\sum_d B(\tau_{d/R})$ 并在 $t=n/R$ 读值。两次望远镜求和各留下 $Q(\tau_{d_{\min}/R})-Q(\tau_{2d_{\max}/R})$，由 $Q(1)=1$ 及无常数项，令 $K\to\infty$ 即得 (6)。负 $n$ 用交换两端。法向非负来自 $P\ge0$。

对 (7)，只把 $\Psi$ 放到磁窗相反的一侧。两端间保留 $a\asymp R$ 步转移，$\|P^a\psi_d\|_2\lesssim d^{-3}\min(1,(d/a)^m)$ 由 (3) 的二次上盖和 $C$ 在一处的 $m$ 阶零点。此即[面稿 (5)](plane.md)的两尾，磁窗之积用 Wick。剩余有限档用 (1)，将一次横差移到全部光滑磁窗。式 (10) 对重叠磁窗也成立，用远处应力代表的 $O(s^{-3})$ 界配磁窗固定矩即可。一次望远镜给 (7)。

## 读数的含义

(6) 给出一条只需原格磁二点、四点作定标及计算的 $o(R^{-6})$ 问题。令 $\mu_\Psi$ 为 $-\log P$ 的谱测度。由[面稿 (8)](plane.md)，
$$
 \begin{aligned}
    \mu_\Psi([0,u])&=O(u^6),\\
    \mu_\Psi([0,u])=o(u^6)&\Longleftrightarrow
                 n^6 E\Psi\Psi_{0,n}\to0
            \Longleftrightarrow b_X(1)=0 \text{ 对每条实际切线}.
 \end{aligned}                                                       \tag{11}
$$
没有证明这些小量。这里单个自旋模板的直径始终有固定上界，确定的**面函数**仍可依赖整面。式 (7) 没有覆盖跨面接触，也不将 $\Psi$ 称作逐格精确守恒张量的迹。

[kernel]: ../20261211-conformal-locality/stress/kernel.md
[ward]: ../20261211-conformal-locality/stress/contact.md
[density]: ../20261211-tangent-uniqueness/box/posterior.md
