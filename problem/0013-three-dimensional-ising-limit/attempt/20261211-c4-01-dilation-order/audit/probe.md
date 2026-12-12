# 外加探针的首根斜率与局部良子窗

本端 ising-01，Lacia。候选。接[子窗的法向与磁荷 (1)–(2)、(10)][filter]和[总质量无原子 (1)–(2)][mass]。另用[非紧列上的局部代换 (2)–(6)][tight]的固定盒部分、[径向截断 (3)][decay]与单场的[局部首根余量][boundary]。本页允许探针与原窗完全不交。无需跨窗二点能量有界，亦不用探针有共同的密度上盖。

## 陈述

场对 $(Z_i,W_i)$、正单位与原宏观场对按[总质量稿][mass]，$g_{Z_i}(1)=1$，两侧全尺度二点平方根一致可比。下文只用 $F_Z\le F_W$、首根前 $J_Z\le J_W$ 和可用 (10) 的场对条件。取非负有界紧支体窗 $f_i,a_i$，$a_i$ 为外加探针，满足
$$
 \begin{aligned}
     &F_{W_i}(f_i)\le1,\qquad F_{Z_i}(f_i)\to1,\\
     &\bigcup_i\operatorname{supp}a_i\subset K\Subset\mathbb R^3,\qquad
        \lim_{r\downarrow0}\limsup_i\sup_x
             F_{Z_i}(a_i\mathbf1_{Q_r(x)})=0 .
 \end{aligned}                                                     \tag{1}
$$
则
$$
    \boxed{\qquad
     \sup_i|f_i|<\infty\quad\Longrightarrow\quad
            D_{a_i}F_{Z_i}(f_i)\longrightarrow0 .
        \qquad}                                                    \tag{2}
$$
$|v|$ 为总质量。既不要求 $a_i\le C f_i$，也不要求 $f_i$ 紧。按有限个小球覆盖、[三点能量 (1)][energy]和首根次可加性，(1) 已使 $F_{U_i}(a_i)+|a_i|$ 有共同上盖 $C$，$U=Z,W$，两侧局部小等价。允许在校准前共同换尺度和位置。若原先归一为 $F_Z(f)=1$、$F_W(f)\to1$，除以 $F_W(f)$ 不改首根方向导数。

不假设全窗总质量有界时，若左端斜率沿一列有统一正下界，下文给出同一场对族内另一列 $\widetilde f_i$ 的近取等，使一份局部良好子窗 $H_i\le\widetilde f_i$ 具有统一正斜率。扰动仍局限于一个固定紧盒。由[子窗稿 (2)][filter]，新列在自身首根的磁荷留数有绝对的正下界。这一步没有控制留数与全窗质量之比。

## 局部小窗在有效输入中只留线性项

在一枚实际切线上写 $Q$ 为实磁荷，$J$ 为虚磁荷，$T(v)=[z^3]J(zv)$。对非负有界紧支窗 $u,w$ 有
$$
   0\le Q(u)+|w|-Q(u+w)\le T(u+w)-T(u).                            \tag{3}
$$
在有限图用[双流删除 (2) 及 Bernstein 性][delete]。若 $v\ge0$，每份带端分量删去后的压差 $A_D(t)=\log Z_G(tv)-\log Z_D(tv)$ 满足 $0\le A_D(1)\le [t^2]A_D(t)$。这是 $A_D(\sqrt t)$ 的凹性。由 $1-e^{-2A}\le2A$ 得
$$
   0\le G(x,y)-\Gamma_v(x,y)\le
               -[t^2]\Gamma_{t v}(x,y)
$$
其中 $\Gamma$ 是实场协方差。对一端用非负 $w$，另一端作磁标，令 $v=u+s w$，再从 $s=0$ 积分到一，即得相应磁标版本。确切地，二阶系数的相反数就是该磁标三次损失在 $v$ 沿 $w$ 的导数。按[远端磁荷传递][charge]在原格除以远端参考二点送远，再用格胞单位传到切线。固定窗均有界紧支，积分后的不等式只涉及实磁荷、总质量与三次项，故得到 (3)。

令 $u_i$ 为固定盒中的正窗，$F_{U_i}(u_i)\le1$。用慢网格中的整格片 $I$，写 $u_{i,I}=u_i\mathbf1_I$，$a_{i,I}=a_i\mathbf1_I$。则对每个固定 $\epsilon>0$ 和每个固定 $n\ge1$，
$$
 \boxed{\quad
       \sum_I\!\left[
          P_{2n+1,U_i}(u_{i,I}+\epsilon a_{i,I})
                            -P_{2n+1,U_i}(u_{i,I})\right]\to0 .
       \quad}                                                       \tag{4}
$$
先证 $n=1$。记 $\mathcal S_i(v)$ 为[三点能量][energy]定义中的三重积分。它与 $T_{U_i}(v)$ 一致双向可比，且
$$
    \mathcal S_i(u+w)\le C_1\big(\mathcal S_i(u)+\mathcal S_i(w)\big).
$$
例如在[随机树 (4)][cut]取由 $u+w$ 选的树，使用 $(x+y)^3\le4(x^3+y^3)$，逐树上盖对 $u,w$ 都由二幂祖先求和成立。也可在每个二幂层用有限重叠的放大盒。令 $L>1$，三次混合系数非负给
$$
 \begin{aligned}
     &\sum_I\big[T(u_{i,I}+\epsilon a_{i,I})-T(u_{i,I})\big]\\
     &\qquad \le L^{-1}\sum_I T(u_{i,I}+L\epsilon a_{i,I})
        \le C_2 L^{-1}\left[ |u_i|+
             L^3\epsilon^3 |a_i|\sup_I F_{U_i}(a_{i,I})^2\right].
 \end{aligned}
$$
先送 $i\to\infty$ 再送 $L\to\infty$ 得证。对 $y u_{i,I},y\epsilon a_{i,I}$ 用 (3) 求和，故在正虚参数 $iy$ 上，所有格的 $J$ 差的和扣掉线性项后趋零。单腿正分式使该和在零点的共同小圆盘内一致有界，因为两类全窗的质量和首根倒数都一致有界。解析唯一性给每个固定阶的 (4)。各差非负，所以限制任意整格或在格内作概率重铺都保留此消失。没有把 $u_i$ 的共同密度上盖代入。

## 斜率给固定盒内的早根

反设 $D_{a_i}F_{Z_i}(f_i)\ge\kappa>0$。抽取场对极限 $(Z,W)$ 和局部测度极限 $f_i\to\nu$、$a_i\to a$，$\nu$ 只须局部有限。取一列 $Q_M$ 递增穷尽空间，边界为 $\nu+a$ 零集。各列限制到固定盒时所需质量上盖由球质量界给出。用[紧列稿 (2)、(4)][tight]的固定盒构造，取一组相容的有效输入 $j_Z(t),j_W(t)$ 和 $\sigma_U=\lim_{t\uparrow1} j_U(t)$。此处只在每个固定盒做代换。原稿用到总质量和紧性的全空间界及其 (3) 都不用。确实对前若干盒在共同大盒上选格，按每个固定盒的有限质量及三点细层估计对角传递即可。于是对每个 $M$ 有
$$
 \begin{gathered}
      j_Z(t)\le j_W(t),\qquad j_U(t)\le t\sigma_U,\qquad
      \sigma_Z\le\sigma_W,\qquad F_W(\sigma_W|_{Q_M})\le1 .
 \end{gathered}                                                     \tag{5}
$$
记 $f_i^M$ 为 $f_i$ 仅保留整格位于 $Q_M$ 的源。

慢网格可同时照顾 $f_i,a_i$ 与其和，选择时对最大固定盒内的和应用[代换误差 (3)–(6)][replace]，则两类源的非负费用都受控。对 $a_i$，(1) 还给[三点细层 (2)][measure]。确实在尺度 $r$ 以下的层和至多为直径 $O(r)$ 以内三点的直径积分乘固定常数。用固定重叠的 $O(r)$ 盒及局部 $F^2$ 乘质量相加即趋零。极限 $a$ 的小球首根也一致变小，由稍大球的三点子源能量上盖传递，或先对固定磨光及连续空间截断传递后取上确界。

对包含 $K$ 于其内部的 $Q_M$，(4) 使 $f_i^M+\epsilon a_i$ 的有效输入正是 $j_U(t)|_{Q_M}+\epsilon t a$。因此在形式级数意义有
$$
 \lim_i J_{U_i}(t(f_i^M+\epsilon a_i))
          =\sum_{n\ge0}P_{2n+1,U}
                 \big(j_U(t)|_{Q_M}+\epsilon t a\big).
                                                                    \tag{6}
$$
这只需[慢网格代换][contact]的各固定阶传递，输入重铺由 $f_i+a_i$ 的重铺上盖，细层条件亦可按该和选择。任意预定有限表的 $\epsilon$ 可共用网格，以下只用一列 $\epsilon\downarrow0$。由 (5)，右端半径至少是 $1/F_U(\sigma_U|_{Q_M}+\epsilon a)$，因为各项非负且输入受 $t(\sigma_U|_{Q_M}+\epsilon a)$ 上盖。

固定小 $\epsilon>0$。由凸性，$F_{Z_i}(f_i+\epsilon a_i)\ge1+3\kappa\epsilon/4$ 于充分大的 $i$。用[径向截断 (3)][decay]，选择依赖 $\epsilon$ 的固定壳宽，使一份壳窗首根倒数至少为 $1+\kappa\epsilon/2$。它必碰 $K$，否则由 $f_i$ 上盖。壳宽固定，因此它被 $f_i^M+\epsilon a_i$ 上盖，$M$ 充分大且固定，与 $i$ 无关。整格约定只需给 $M$ 另留一圈固定距离。另一方面在某个固定小球尺度，每球上该合窗首根倒数至多为 $1+\kappa\epsilon/4$，因 $F_{Z_i}(f_i)\le1$。按[紧列稿 (6) 的证明][tight]用[单场局部余量][boundary]，早根的磁荷留数有共同正下界。因此 (6) 在 $Z$ 侧的级数半径至多 $(1+\kappa\epsilon/2)^{-1}$。写 $\sigma=\sigma_Z$，得到
$$
              \sup_M F_Z(\sigma|_{Q_M}+\epsilon a)
                           \ge1+\kappa\epsilon/2 .
                                                                    \tag{7}
$$
可以预先增大 $M$，因 $\sigma$ 固定且首根对正测度单调。

## 局部消失的余窗与独立小探针

以下简单事实解决外加探针与原窗不相容的问题。设 $F_{Z_i}(u_i)\le1$，且 $|u_i|$ 在每个固定盒上的质量趋零。若 $b_i$ 满足 (1) 对 $a_i$ 的支撑及局部小条件，且 $F_{Z_i}(b_i)\le1$，则
$$
                   \limsup_i F_{Z_i}(u_i+b_i)\le1 .                \tag{8}
$$
若有固定 $\delta>0$ 和首根倒数大于 $1+\delta$ 的子列，照 (7) 先用径向截断改在固定盒。可将盒放大到包含全部 $b_i$，故该盒上的合窗首根倒数至少为 $1+\delta/2$。它的局部首根倒数至多 $1+\delta/4$，故首极点留数有共同正下界。可是在该盒内，$u_i$ 的质量趋零，实磁荷 $Q$ 与只用 $b_i$ 的差至多为实参数乘这份质量。合窗的 $F$ 至多二且质量有界，故在共同小圆盘内用解析唯一性，所有固定阶的系数差均趋零。$b_i$ 的各阶磁荷系数由 $|b_i|$ 上盖，与合窗各阶的 $c(1+\delta/2)^{2k+1}$ 下盖矛盾。这里 $G(u_i,b_i)$ 可以很大。

一个定量顺序的表述更方便。给定 $\delta>0$、探针的支撑及局部小条件的共同模，存在固定大盒 $Q_{R_0}$ 和 $\xi>0$，使
$$
       |u_i|_{Q_{R_0}}<\xi,\quad F_{Z_i}(u_i),F_{Z_i}(b_i)\le1
          \quad\Longrightarrow\quad F_{Z_i}(u_i+b_i)\le1+\delta .
                                                                    \tag{9}
$$
否则按 $R_0\to\infty,\xi\downarrow0$ 对角取列即违 (8)。这里 $|u|_Q=\int_Q u$。

## 只换固定一盒而保留外窗

选固定 $s>0$ 充分小，令 $b_i=s(a*\varphi_{\epsilon_i})$，其中 $\epsilon_i\to0$ 足够慢。取共同的上盖 $F_{Z_i}(b_i)\le1$ 并保留 (1) 的局部小条件。可以预先规定这样的共同模。对每个整数 $n$ 取半径 $r_n\downarrow0$，使固定 $Z$ 上的 $s a$ 及所有充分细磨光在半宽 $4r_n$ 的任意球有首根倒数至多 $1/(4n)$，由前述三点细层条件即可。若有需要，先用同一正核在固定 $Z$ 上把全部磨光的局部界统一为对 $s a$ 本身的局部界，因为卷积后限制到球受各平移限制的均值上盖。对一枚固定磨光，在实现列上先传前若干层的有限覆盖，充分细的层则用该磨光密度上盖及 $r^{3-\beta}$ 的共同衰减。具体可预先取 $r_n\le2^{-n}$，使每枚固定磨光都只需验证有限多个 $n$，故取 $\epsilon_i$ 足够慢即可让所有 $n$ 的上盖均为 $1/n$。

以 $\delta=s\kappa/16$ 取 (9) 中的 $R_0,\xi$。选固定 $Q_R$ 严格包含 $Q_{R_0}$ 和 $K$ 的一个邻域。以下只改变 $Q_R$ 内的原窗，盒外仍保留原来的 $E_i=f_i-f_i^R$。取递增的大集限制 $h_l\uparrow \sigma|_{Q_R}$，支撑与边界有正距，磨光后小球首根一致趋零，见[紧列稿 (5) 前][tight]。固定 $l_0$ 充分大使
$$
                        |\sigma|_{Q_R}-|h_{l_0}|<\xi/2 .
$$
对每个 $l\ge l_0$，如[紧列稿 (5)–(6)][tight]先取足够慢的磨光半径 $\epsilon_i\to0$，记
$$
       c_{i,l}=h_l*\varphi_{\epsilon_i}+E_i,\qquad
        H_i=h_{l_0}*\varphi_{\epsilon_i},\qquad a_i'=a*\varphi_{\epsilon_i}.
$$
对两侧 $U$ 均有
$$
                         \limsup_i F_{U_i}(c_{i,l})\le1 .           \tag{10}
$$
该处须核对无界总质量的改动。固定盒上的代换及半径上盖原样成立，因 (5)、$h_l\le\sigma|_{Q_R}$，大盒外不进入任何系数。若全窗有固定余量的早根，原稿用半径平均切分的地方改用[径向截断 (3)][decay]。取足够宽的固定段使该段首根仍有一半余量，此段必碰 $Q_R$，因为外原窗 $F\le1$。于是可改在固定大盒的整格限制，按原稿单场局部余量和系数上盖得矛盾。这证明 (10)。

对每个固定 $M>R$ 和固定小 $\epsilon>0$，保留 $Q_M$ 内整格，按[紧列稿 (5)][tight]将内窗换为 $h_l+\epsilon a$ 的磨光。内外保持正距，故各固定阶的极限形式级数为
$$
         \sum_{n\ge0} P_{2n+1,Z}
           \big(t(h_l+\epsilon a)+j_Z(t)|_{Q_M\setminus Q_R}\big).
                                                                    \tag{11}
$$
原窗在 (6) 的级数以 $j_Z(t)|_{Q_R}$ 代替这里的 $t h_l$。因 $t h_l\uparrow t\sigma|_{Q_R}\ge j_Z(t)|_{Q_R}$，当 $l\to\infty$ 时，(11) 的每个固定阶未必逐项支配 (6)，但在每个固定 $0<t<1$ 的非负实轴求和值至少在极限下盖 (6) 的和，允许发散。确实固定外层阶 $n$ 用从下收敛传递，见[固定测度稿][measure]，随后对 $n$ 用单调收敛。预先对每个固定阶的极化作正系数展开即可识别数值与级数和，输入在固定盒内由同一三点范数有限的测度上盖。

取 $M$ 如 (7) 的证明，则 (6) 在每个 $1/(1+\kappa\epsilon/2)<t<1$ 都发散。故由 (11) 及单腿分式必有
$$
    \liminf_{l\to\infty}\liminf_i F_{Z_i}(c_{i,l}+\epsilon a_i')
                             \ge 1+\kappa\epsilon/2 .               \tag{12}
$$
更明确地，若左端严格较低，可沿相应两层子列在 $t$ 取到首根以前的统一正余量，且 $t>1/(1+\kappa\epsilon/2)$。只取 $Q_M$ 内整格的窗，质量有共同上盖，故所有部分和均由单腿分式一致上盖。先传每个有限和，再送部分和上限到无穷，就给 (11) 在这批 $l$ 的共同上盖，矛盾。这里不需要 (7) 对固定 $M$ 达到上确界，只用该式证明中先取得的早根。

## 向良子窗移交

取 $\epsilon\downarrow0$，每一步先取充分大的 $l$，然后取充分大的 $i$。按 (10)、(12)，可使 $c=c_{i,l}$ 及 $v=c+\epsilon a_i'$ 满足
$$
 \begin{aligned}
       F_{W_i}(c)&\le1+\kappa\epsilon/24,\qquad
       F_{Z_i}(v)\ge1+\kappa\epsilon/3,\qquad
       F_{W_i}(v)\le1+C'\epsilon .
 \end{aligned}
$$
故 $v$ 在两场为近取等，且凸性给 $D_{a_i'} F_{Z_i}(v)\ge\kappa/4$。记 $\alpha=D F_{Z_i}(v)$，则 $\alpha(v)=F_{Z_i}(v)$，$\alpha(u)\le F_{Z_i}(u)$ 对任意非负 $u$ 成立。置 $e=c-H_i$，在 $Q_{R_0}$ 内仅有良集余量的磨光，质量至多 $\xi/2$。由 (9) 作用于 $e/\max(1,F_{W_i}(c))$ 与 $s a_i'$，
$$
             F_{Z_i}(e+s a_i')\le 1+s\kappa/16+o(1) .
$$
因此
$$
 \boxed{\quad
    \alpha(H_i)=F_{Z_i}(v)+(s-\epsilon)\alpha(a_i')
                            -\alpha(e+s a_i')\ \ge\ s\kappa/8
                     \qquad\text{于充分晚的试验}.
     \quad}                                                        \tag{13}
$$
$H_i$ 的支撑及局部小条件在选列时固定保留，因为 $l_0$ 固定。上式可先在有界密度上取导数，见[有界密度的单根][simple]，也可对每张表中的 $H_i,e,a_i'$ 同时用同一核作任意精细的正磨光，保留数值余量再用相同推导。最后将 $v,H_i$ 同除以 $F_{Z_i}(v)$，得到所需的近取等和正斜率子窗。若原窗全质量一致有界，新窗也有共同上盖，因为 $|h_l|\le|\sigma|_{Q_R}$，$R$ 是在 $\epsilon\downarrow0$ 前固定的。由[子窗稿 (10)][filter]矛盾，证明 (2)。

当原窗质量无界，(13) 和[子窗稿 (2)][filter]仍给**更换后**的近取等列以首根磁荷绝对留数下盖。此下盖不能直接与[总质量无原子][mass]比较。若在 (5) 的局部极限中 $\sigma$ 恰有有限总质量，则可直接用 (7) 取 $\sigma|_{Q_M}$ 的共同磨光加 $\epsilon a_i'$，令 $M\to\infty$ 充分慢。此时 (10) 由 (5) 和卷积立即给出，仍可在 (13) 取固定 $H_i$，新窗总质量有共同上盖，故也排除。尚未排除 $\sigma$ 本身总质量无穷而原窗质量也无界的情形。

[filter]: ../walk/filter.md
[mass]: ../rank/mass.md
[tight]: tight.md
[decay]: ../rank/decay.md
[boundary]: ../walk/boundary.md
[energy]: ../../20261211-ising-c4-09/limit.md
[cut]: ../terminal/cut.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[measure]: ../walk/charge.md
[contact]: ../walk/contact.md
[replace]: ../walk/replace.md
[odd]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[simple]: ../terminal/measure.md
