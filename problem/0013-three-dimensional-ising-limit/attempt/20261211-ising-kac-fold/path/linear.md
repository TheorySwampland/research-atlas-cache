# 一次位置权的二阶时间接触

采用[三标记正则 (1)–(7)](smooth.md)，另用 05 [链式法则 (1)–(3)][chain]、[交换式 (6)][comm]、07 [正传递][transfer]、t16w [刚体通量 (6)–(8)][flux]、本端 [位置余量 (1)–(2)][loss]。仍为候选推导。此处**只用一次位置权**，不需要二次权的修正伸缩或接触系数。

## 陈述

沿用[正则稿](smooth.md)的 $\mathscr P,\mathscr A,\mathscr R,\Gamma,\Gamma_i$。记 $A$ 为非负法向生成元，$B=B_i=L_{y_i}$，$\partial=\partial_i$ 是将读数支撑沿第 $i$ 个方向平移的导数，$\partial \xi(f)=-\xi(\partial_{x_i} f)$。$Y=Y_i$ 为乘子 $y_i$，$m_t(f)=P_t\xi(f)$，$B_t^x=D m_t^x$。$Q$ 表一次标记，$q=\pi Q$，$\mu=\pi M$。$u\in\mathscr P$，$a\in\mathscr A$，取标记测试 $v=a D u$。则
$$
 \begin{aligned}
    \delta v&=a Au-\Gamma(a,u),\qquad
        \delta_i v=a Bu-\Gamma_i(a,u),\\
    R_i(v)&= a\partial u+(Aa)Bu-(Ba)Au
        -\Gamma(a,Bu)+\Gamma_i(a,Au)\\
           &\hspace{26mm}+\Gamma(u,Ba)-\Gamma_i(u,Aa).
 \end{aligned}                                                       \tag{1}
$$
其中 $\delta=D^*$，$\delta_i=D^*Y$。这些实际向量不依赖具体表示。若取这种 $v$ 的有限和，以下结论按线性延拓。对所有光滑紧支实窗 $f$ 有
$$
 \boxed{\begin{aligned}
     &\lim_{t\downarrow0}
       \left\langle v,\int (y_i-x_i) f(x)K^2 B_t^x(y)\,d^2x
                                                    \right\rangle_{\mathscr H}\\
     &\qquad\qquad =
            -\langle\delta v,\partial\xi(f)\rangle
                    + E\int f(x) D_x R_i(v)\,Q(dx) .
 \end{aligned}}                                                      \tag{2}
$$
第一项由混合分部正好是 $\int \partial_{x_i} f(x)\,a b_u(x)\,dq$。第二项使用 (1) 的 $R_i(v)\in\mathscr R$ 和[正则稿 (2)](smooth.md)。特别 $a=1$ 时，(1) 的 $R_i=\partial u$，于是
$$
       \lim_{t\downarrow0}\left\langle D u,\int (y_i-x_i) f(x)
                    K^2 B_t^x(y)\,d^2x\right\rangle_{\mathscr H}
                        =2\int \partial_{x_i} f(x)b_u(x)\,dq .       \tag{3}
$$
一般 $a$ 的 (2) 不能只凭刚体通量公式得到。

## 预测光滑函数的仿射关系

正高度预测 $w\in\mathscr P$ 的 $Aw,Bw,\partial w$ 都有正高度有界代表。可用[分离壳的平移][translation]及[刚体通量][flux]，在固定支撑周围取刚体速度并在远离面的一圈过渡；导数是原读数乘该圈上的有界应力替身的预测。对 $\mathscr A$ 的作用为
$$
  L_h\psi(w)=\sum_j \psi_j L_h w_j
               -\sum_{j,k}\psi_{jk}\Gamma_h(w_j,w_k),
                  \qquad h=1,\ y_i .
                                                                    \tag{4}
$$
$h=1$ 即 05 [链式 (2)][chain]。$h=y_i$ 的 $B$ 在本页按 $D^*Y D$ 解读。$Y D u\in\mathscr H$ 由全局上盖和[正则稿 (3)](smooth.md)。先与预测核配对并按[通量远环][flux]去掉位置截断，得到 $D^*Y D u=B u$，再用链式和乘积法则即得 (4)。每个 $a\in\mathscr A$ 的 $Aa,Ba$ 都在物理型域，梯度和乘一份 $Y$ 的梯度均在 $\mathscr H$，由正则稿 (3)、(6) 和 $a$ 的有界导数。

要用下列形式的刚体关系：
$$
          \langle B u_0,A v_0\rangle-\langle A u_0,B v_0\rangle
                 =\langle\partial u_0,v_0\rangle,
                      \qquad u_0,v_0\in\mathscr A .                \tag{5}
$$
两者均为单个预测时是 05 的[交换式 (6)][comm]。不能假设一般乘积也是单个正高度预测。先在 $\mathscr P$ 上用刚体运动得到
$$
                    B P_s w=P_s B w+s P_s\partial w .
$$
这与 [位置余量 (1)][loss] 的号相同。故 $w\in\mathscr P$、$v_0\in\mathscr A$ 时
$$
          \langle Y D w,D P_s v_0\rangle
              =\langle w,P_s B v_0+s P_s\partial v_0\rangle .        \tag{6}
$$
这里用 $B$ 与 $P_s$ 各自的对称性和 $\partial$ 的反对称性。

说明 $w$ 可以在 $\|w\|_2+\|Y D w\|_{\mathscr H}$ 的范数下从预测扩到 $u_0$。固定 $h>0$，把 $u_0$ 换成只给半径 $R$ 面片的条件均值 $u_{0,R}$，有 $\|u_{0,R}-u_0\|_\infty\le C R^{-p}$，$p>1$，由 05 [全记录影响][osc]、[远片比较][remote]逐预测应用。对只读半径 $R$ 面片、上确界至多一的 $b$，当 $R\gg 1+h$ 有
$$
                   \|Y D P_h b\|_{\mathscr H}\le C_h R .           \tag{7}
$$
确实 $|y|\le C R$ 用正时间梯度算子界。$|y|\gg R$，$E[|D P_h b(y)|^2M(dy)]$ 的密度至多 $C R^3 |y|^{-6}$。按[全平面尾][tail]的两段估计，宽 $l$ 的小根在 $y$ 处付到 $c|y|$ 的振幅，另一端将有界读数从 $C R$ 传到 $c|y|$，两段平方均值分别为 $O((l/|y|)^3),O((R/|y|)^3)$，可取分离替身。乘回 $d_2(l)$ 并去小根即可。这证明 (7)。因此对二幂 $R$，$Y D P_h u_{0,R}$ 的相邻差至多 $C_h R^{1-p}$，可和。$D P_h u_{0,R}$ 已有普通二次收敛，乘法闭性识别出所得极限。最后 $h\downarrow0$，$D P_h u_0=S_h D u_0$，由标记半群保正和 $|D u_0|\le C$ 得一致确定上盖。$Y$ 在 $\mathscr H$ 中平方可积，故普通二次收敛及截尾给 $Y D P_h u_0\to Y D u_0$。$P_h u_{0,R}$ 都是允许的正高度局部预测。这完成逼近。

于是 (6) 可取 $w=u_0$。左端为 $\langle B u_0,P_s v_0\rangle$。对 $s$ 取零处右导数，利用 $u_0,v_0\in\operatorname{Dom}A$，即得 (5)。

## 消去平方场上的二阶作用

对含 $\Gamma$ 的向量，$A,B$ 暂只在配有正高度预测测试的弱式中使用。由 (5) 在 $a,u,au$ 的关系和 (4) 得
$$
      A\Gamma_i(a,u)-B\Gamma(a,u)
       =\Gamma_i(Aa,u)+\Gamma_i(a,Au)
                       -\Gamma(Ba,u)-\Gamma(a,Bu).                  \tag{8}
$$
具体将 $A B(au)-B A(au)$ 中的内层先按 (4) 展开，外层对乘积仍用弱链式。所有含 $[A,B]u$ 和 $[A,B]a$ 的项，分别与测试再乘 $a$、再乘 $u$ 配对，仍在 (5) 的范围内。它们给出 $\partial(au)$，与原弱式左侧消去。交叉的 $Aa\,Bu$ 和 $Ba\,Au$ 两两消去，除以二即得 (8)。弱链式在此只要求 $Aa,Ba$ 等向量有上节已证的一次梯度及位置余量，故可直接在 $D$ 的配对上展开。

把 (8) 用在 (1) 中，得
$$
               A\delta_i v-B\delta v=R_i(v) .                      \tag{9}
$$
确实 $A(a Bu)-B(a Au)$ 先给出 (1) 第一组乘积及 $-2\Gamma(a,Bu)+2\Gamma_i(a,Au)$，减 (8) 得所列各项。所需的额外正则性恰是 $R_i(v)\in\mathscr R$。若 $a=\psi(w)$，用 (4) 分别展开 $Aa,Ba$，最后两项中出现 $D\Gamma,D\Gamma_i$ 的部分合为
$$
             \sum_{j,k}\psi_{jk}\{
                  \Gamma_i(u,\Gamma(w_j,w_k))
                       -\Gamma(u,\Gamma_i(w_j,w_k))\}.
$$
根据[正则稿 (6)](smooth.md)，花括号就是该稿 (1) 最后一类积分的两项。其它项只有预测和单个 $\Gamma$，或同类量的乘积。这里若有两个 $\Gamma$ 的乘积，也直接适用[正则稿 (2)](smooth.md)：取一次普通乘积微分，所需上界为该稿 (3) 中 $Z$ 的固定次幂。特别地 $R_i(v)$ 由 (9) 及预测稠密性唯一决定。

## 取时间入口

将 (9) 配 $A m_t(f)$，并减掉 $\langle\delta v,A^2 m_t(x_i f)\rangle$。用
$$
             B A m_t(f)=A^2m_t(x_i f)
                         -\partial m_t(f)+t\,\partial A m_t(f)
$$
得到 (2) 左侧在固定正时间的值恰为
$$
            \langle\delta v,-\partial m_t(f)+t\partial A m_t(f)\rangle
                              +\langle R_i(v),A m_t(f)\rangle .
$$
这是用 $K^2 B_t[f]=D A^2m_t(f)$，由正时间交织。第一项按谱演算收敛，$t A P_t\partial\xi(f)\to0$。第二项用[正则稿 (2)](smooth.md)，得到 (2)。$a=1$ 时移一次水平平移导数即得 (3)。若此时直接用刚体公式也能得到 (3)，上述推导保留了非线性记录乘子。

[chain]: ../../20261211-ising-c4-05/energy/chain.md
[comm]: ../../20261211-ising-c4-05/energy/second.md
[transfer]: ../../20261211-ising-c4-07-radial-comparison/shell/transfer.md
[flux]: ../../20261211-conformal-locality/choice/comparison/flux.md
[translation]: ../../20261211-conformal-locality/local/translation.md
[remote]: ../../20261211-conformal-locality/choice/comparison/remote.md
[osc]: ../../20261211-ising-c4-05/oscillation.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/shell/tail.md
[loss]: ../generator/loss.md
