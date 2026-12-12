# 正时间反向转动与全线联合谱

Lacia，`ising-02`。采用[全部调和列](poly.md)的三维临界 Ising 模型、伸缩不变概率、有限剪切谱、二位置分支及候选前提。保留该稿 (1) 的附加条件，仅在一枚非零实光滑窗 $a=h d$ 上有 $c=Ta$。记 $H=\mathsf M^2,\ J=\mathsf M S$，$\theta=2\arcsin\sqrt w$，$x=\lambda>0$。本页绕过零长度边界，给出一族真实物理波的质量与大自旋极限。

## 联合谱极限

设 $\sigma_a$ 是 $a$ 的权角测度。令
$$
    \mathscr H_+=L^2((0,\infty)_x\times(0,\infty)_r\times(0,\pi)_\theta,
                                        dx\,r\,dr\,d\sigma_a),
$$
$\mathscr H_{\mathbb R}$ 将 $x$ 轴换成全实轴。记 $\tilde u$ 为零延拓，$\widehat u$ 为 $\tilde u$ 在 $x$ 上按 $e^{-ikx}$ 取的酉 Fourier 变换。由[全部调和列 (2)、(10)–(11)](poly.md#角空间的显式表示)有到物理空间的等距嵌入 $\mathcal I$，约定
$$
  \mathcal I\big(x f(x)F(\theta)(-xr/2)^j e^{-xr/2}\big)
                                        = f(x)F(\theta)u_j ,
                 \qquad u_0=a,\quad u_{j+1}=(T-j-1)u_j.             \tag{1}
$$
令 $E_n u=\mathcal I(e^{in\theta}u)$。则对任意 $u,v\in\mathscr H_+$ 及有界连续函数 $\Psi$，
$$
 \boxed{\quad
   \lim_{n\to\infty}
        \langle E_n u,\Psi(\mathsf M,J/n)E_n v\rangle
       =\int\overline{\widehat u(k,r,\theta)}\,\widehat v(k,r,\theta)
                   \,\Psi\!\left(\sqrt{k^2+r^2/4},-k\right)
                            dk\,r\,dr\,d\sigma_a .
       \quad}                                                       \tag{2}
$$
右边以全线 Fourier 变换计算。未要求 $\mathcal I\mathscr H_+$ 约化总质量或转动，也未给 $H$ 在 $x=0$ 指定边界条件。

于是 $S/n$ 的极限在 $(-1,1)$ 上，密度由 $-k/\sqrt{k^2+r^2/4}$ 推前得到。对 (1) 中 $j=0,\ f$ 非零光滑紧支、$F$ 非零的单个张量，极限在每个非空的内比值开段均有正质量。事实上此时 $\widehat u$ 的径向部分是 $x f(x)$ 的 Laplace 变换在 $r/2+ik$ 的值，除孤立零点外非零。推前中 $r>0$，因此端点及零质量本身均无原子。真实无零质量和 $J=\mathsf M S$ 沿用 07 [乘子链稿](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)的候选上游。

## 角窗与正长度微分式

在 (1) 上可乘任意有界角窗。确实在[全部调和列 (2)](poly.md#结果)的内积等式中，两侧各乘一个角窗仍成立。先用实光滑角乘子，按角型引理和 $[T,F]=0$ 逐次得到 $F u_{j+1}=(T-j-1)F u_j$，再交叉配对及普通稠密逼近。因而角内积对 $\sigma_a$ 的密度恰是该稿的阶乘系数，得 (1) 的等距性。逐 $x$ 作带指数权的多项式稠密逼近，得定义域为全部 $\mathscr H_+$。

对光滑紧支于 $x,r>0$ 的函数乘光滑角窗，物理质量平方为
$$
                H\mathcal I u=\mathcal I(-\partial_x^2+r^2/4)u .     \tag{3}
$$
这是[全部调和列 (11)](poly.md#质量微分式)的逐窗版本。另一方面，(1) 中 $f$ 光滑紧支于正长度，$F$ 为光滑角函数，这些向量的张成记为 $\mathscr C$，取在 $\mathscr H_+$ 中。关键是
$$
      \boxed{\quad
         E_n u\in\operatorname{Dom}J,\qquad
          J E_n u=e^{in\theta}J\mathcal I u+in E_n\partial_x u
                              \qquad(u\in\mathscr C).
          \quad}                                                    \tag{4}
$$
第一项中物理角乘法仅在所用二位置谱上读，$J\mathcal I u$ 在这份谱上有支撑，但未要求在 $\mathcal I$ 的像中。

## 单项式的局部代表

先对任意 $j,z\ge0$ 整数，在正长度紧带及所用角支撑附近构造 $x^z F u_j$ 的局部普通代表 $w$，满足 $w\in\mathcal V\cap\operatorname{Dom}J$。沿用[全部调和列 (7)–(8)](poly.md#有限时间多项式转到差式)的有限读数开邻域、时间核与足够多层内窗。

取 $k=z+2j$，将 $x^k F a$ 在外侧作光滑径向截断，记为 $v$。由该稿 (4)–(5)，它在内带有 $H^{k+2}v=0$ 的局部型式，且
$$
          H^j v=x^z F\sum_{\ell=0}^j d_{j\ell}(z)u_\ell,\qquad
           d_{jj}(z)=(-2)^j\prod_{l=0}^{j-1}(k-l+1)\ne0 .
$$
取相应短时间平滑 $\Phi$，则 $H^j\Phi v$ 是此右端的局部代表，且其 $J$ 像为普通向量。在内邻域只见所用二位置角支撑。逐 $j$ 消去较低列即得 $w$。不同构造的局部值相同时，$J$ 像在小邻域也相同，由 08 [转动局部性 (3)](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md#转动的局部性)保证。

若 $w_\theta$ 为 $\theta x^z F u_j$ 的同类局部代表，$\Theta$ 为角恢复，则在内邻域有
$$
        J w_\theta-\Theta Jw=D_0(x^z F u_j),\qquad
                                  D_0=\partial_x+T/x .              \tag{5}
$$
确实在 $H^j\Phi v$ 上，该差按前稿 (8) 读为 $H^j D_0(x^k F a)$ 的局部代表。这里使用 $c=Ta$ 及角乘法与 $T$ 的交换。在 (1) 对应的多项式上，$H$ 和 $D_0$ 的局部微分作用可交换。由 (3) 的同一共轭计算，二者分别为 $-\partial_x^2+r^2/4$ 和 $\partial_x$。也可代前稿 (4) 直接验证。因此逐 $j$ 的消项也给 (5)。

## 将局部代表用于紧支测试

说明如何从 (5) 得到真正的 $J$ 域。固定一枚 $f$ 的支撑，用稍大的有限读数邻域取三个局部代表 $w,w_x,w_\theta$，分别恢复 $F u_j,x F u_j,\theta F u_j$。这里所需全部二位置都在正长度与开角的紧盒，可用[正侧权稿的双平顶恢复](../pencil/ladder.md#短时间平滑不改变指定盒)，在一枚邻域内取光滑实读数 $X,\Theta$。取实光滑读数窗 $q$ 支在局部代表有效的内层并在目标紧支撑的完整读数邻域恒一，留有正间隔。

令 $P=P(X,\Theta)$，其中作为标量函数取 $P(x,\theta)=f(x)e^{in\theta}$。物理向量 $v=f(x)e^{in\theta}F u_j$ 在质量图内，其支撑在 $q=1$ 的邻域。对 $u\in\mathcal E$ 用 07 [乘子链](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)及局部性，有
$$
                    \langle Ju,v\rangle
              =\langle J(q u),v\rangle=\langle J(q u),P w\rangle .
$$
末式因 $v$ 与 $P w$ 在 $q$ 的支撑邻域相同，$J(q u)$ 在其外用局部性消去。所有图对偶等式均可先在内外窗之间插入另一枚等于一的光滑窗。

实 $P$ 时展开 $J(P q u)$，一次项将 $P_i$ 移到 $[J,X_i]$ 内，其中 $(X_1,X_2)=(X,\Theta)$。所用恒等式为
$$
 [J,X_i](P_i q u)
       = P_i[J,X_i](q u)-\sum_l P_{il}\mathcal B(X_i,X_l)\,q u .
$$
随后在配对中把 $J$ 移到 $w$ 或 $w_i$，后者可用是因为 $X_i w=w_i$ 在该邻域。于是 $\langle Ju,v\rangle$ 等于 $u$ 配以下普通向量，复 $P$ 按线性延拓，
$$
        q\left(P Jw+\sum_i P_i(J w_i-X_i Jw)
                    -\tfrac12\sum_{i,l}P_{il}\mathcal B(X_i,X_l)w\right).
                                                                    \tag{6}
$$
推导中把 $J$ 移到已有普通代表的一端，未假设 $J(X_iw)$ 有全局定义。07 原测试在 $\operatorname{Dom}\mathsf M\cap\operatorname{Dom}J$ 的共同图稠密，后者经质量截断在 $\operatorname{Dom}J$ 图中稠密，故 (6) 给 $v\in\operatorname{Dom}J$ 和 $Jv$ 的普通代表。

在 (6) 的二位置支撑上只有 $\mathcal B(X,\Theta)=\mathcal B(\Theta,X)=-1$，两枚对角元为零。因而调制后除 $e^{in\theta}$ 乘未调制像外，多出
$$
       in e^{in\theta}\big(f D_0(F u_j)+f' F u_j\big).
$$
用 (5) 及 (1) 下 $D_0$ 的共轭即得 (4)。

## 正时间平移

在正半轴写 $(\tau_t u)(x)=\tilde u(x-t)$，$t\ge0$。则
$$
                 \|e^{itJ/n} E_n u-E_n\tau_t u\|
                             \longrightarrow0
                                   \qquad(u\in\mathscr H_+).         \tag{7}
$$
先取 $u$ 光滑紧支于 $x,r>0$，乘一枚光滑角窗。对 $0\le s\le t$，$\tau_s u$ 支在同一正紧带。用一条由 $\mathscr C$ 中固定有限个向量及光滑时间系数组成的 $w(s)$ 逼近 $\tau_s u$，使普通范数、时间导数与 $\partial_x$ 导数在该时间段一致逼近。

具体在 (1) 逆变换中置 $y=xr$，先对
$$
                x^{-1}e^{y/2}(\tau_s u)(x,y/x,\theta)
$$
在固定的 $s,x,y$ 盒作有限张量近似，至一阶导数一致，并保持 $x,y$ 支在稍大正紧带。可先取稍大盒作周期光滑延拓并截 Fourier 和，再乘固定外窗。将每个 $y$ 因子在 $L^2(y e^{-y}dy)$ 的 $T_0=y\partial_y+1-y/2$ 图中用多项式逼近，见[角表示 (10)](poly.md#角空间的显式表示)。正紧 $x$ 带上，普通径向导数经这次换元只需原张量的径向导数和 $T_0/x$，故得所称逼近。

对固定的 $w$，按 (4) 有
$$
       \partial_s\big(e^{-isJ/n}E_n w(s)\big)
          =e^{-isJ/n}E_n(\partial_s+\partial_x)w(s)
                      +O_w(n^{-1})
$$
于普通范数。余项只涉及有限枚普通 $J$ 像。积分，先取 $n\to\infty$ 再解除逼近，因 $(\partial_s+\partial_x)\tau_s u=0$ 得 (7)。一般 $u$ 用等距性。这里只需正时间，负时间若越过零边界，未作相同断言。

## 联合变换

固定 $s,t\in\mathbb R$，先取两枚光滑正紧带测试，角与 $r$ 也取光滑紧支。取 $R$ 足够大使 $R,R+t\ge0$，且两枚平移后的测试支在 $x>|s|$ 并有正的外留余量。由 $J,\mathsf M$ 强对易，
$$
 \begin{split}
    \langle E_n u,\cos(s\mathsf M)e^{itJ/n}E_n v\rangle
       =\langle e^{iR J/n} E_n u,\cos(s\mathsf M)
                                e^{i(R+t)J/n}E_n v\rangle .
 \end{split}
$$
用 (7) 替换两槽。对 $\tau_{R+t}v$，全线微分式 $-\partial_x^2+r^2/4$ 的余弦解在这段时间内支在 $x>0$。这是标准的一维有限传播，也可对 $r$ 的紧支撑用自由波正弦商和有界势 $r^2/4$ 逐次代入，每项扩大不超过所用时间。解及其导数在稍大盒内仍光滑。由 (3)，嵌入 $E_n$ 后解真实质量波，故由唯一性与真实余弦作用相同。角调制因两槽相同而消去。于是极限为
$$
  \left\langle \tilde u,\,
        \cos\big(s\sqrt{-\partial_x^2+r^2/4}\big)
                                      \tau_t\tilde v\right\rangle_{\mathscr H_{\mathbb R}} .
$$
这里 $\tau_t$ 在全线上允许正负时间。由等距性与普通稠密性得所有两槽的结论。对角情形把质量坐标作正负等权延拓，所得即二维特征函数逐点收敛，极限连续于原点。由特征函数连续性定理得弱收敛，再取质量绝对值并极化得 (2)。

**范围。** 这一结论用 (1) 号列等式 $c=Ta$ 的光滑窗版本，未把可测窗上的等式自动传给 $J$。正时间平移足以计算同一角调制下的联合谱极限，未确定无调制时的质量反射系数。
