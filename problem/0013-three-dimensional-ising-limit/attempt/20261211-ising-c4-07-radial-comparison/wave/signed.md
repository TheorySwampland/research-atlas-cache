# 一侧二次剖面的带符号自旋矩

使用[紧剖面的调和波正则性](regular.md)、[双对易子传递 (5)](transfer.md)和 [06 的高横向尾 (1)](../../20261211-c4-06-exterior-response/light/isometry.md)。均沿伸缩不变概率的增广网及其上游候选前提。对 $p\in\mathbb R$ 写 $\nu(p)=I-\int e^{ipx}\mu(dx)$。本页 $J=MS$ 是静止系自旋乘质量，固定 $Z_1$ 作为基准。

## 结论

令 $\epsilon_1,\epsilon_2$ 为任意两个固定实数，$f(x)=x^2(\epsilon_1\mathbf1_{x>0}+\epsilon_2\mathbf1_{x<0})$。记
$$
   D_0=(1+M^2)^{1/2},\quad A=J/(1+M^2),\quad U=D_0G(f)Z_1 .
$$
$G(f)$ 由交换谱的二阶矩定义，$U$ 存在。对 $R\ge2$，
$$
 \boxed{\begin{split}
      \|\mathbf1_{|A|>R}U\|^2&\le C/R,\\
      |\langle U,A\mathbf1_{|A|\le R}U\rangle|&\le C .
 \end{split}}                                                       \tag{1}
$$
特别可取正侧、负侧及其任一实组合。因此相应实交叉矩也一致有界。第二行是带符号的量，未声称绝对一阶矩有限。$A$ 的号整体反转不影响 (1)。

## 位置测度

在 $\mathbb R^\times$ 上写 $m_s(E)=\langle Z_s,\mu(E)Z_s\rangle$。所需的只是
$$
       m_1\{L\le|x|\le2L\}
          \le C\begin{cases}L^{-1},&0<L\le1,\\ L^{-3},&L\ge1.\end{cases} \tag{2}
$$
大端由 [06 等距稿](../../20261211-c4-06-exterior-response/light/isometry.md#结论)的模糊极限在稍大紧环取上盖。小端因 $Z_1=Z-v_1$，$v_1$ 是 Hilbert 向量，$m_0$ 在此环为 $O(L^{-1})$。后者直接用 $\mu\{L\le|x|\le2L\}\le\min(1,\kappa/L^2)$ 及 $\|\mathbf1_{\Lambda>l}Z\|^2\le C/l$。另外 $m_{-1}=m_1$，因内部实结构将 $Z_1$ 送到 $Z_{-1}$。

对实有界光滑 $h$ 满足 $h(0)=0$，按[调和波能量式 (1)](../../20261211-ising-c4-02-entropy/harmonic.md)及速度饱和，
$$
      \|D_0G(h)Z_1\|^2
      \le\int |h'(x)-h'(0)|^2\,dm_1(x).                              \tag{3}
$$
复杂剖面可分实虚两项，多付常数二。这里并不要求 $Z_1$ 为实向量。估计也用于至多线性增长的剖面与有界差商的图极限，具体在下一段按差商说明。

## 参数导数的消去

把[正则稿 (3)](regular.md#绕开真实应力余项求导)的微分式写成
$$
 \|J(s^2+M^2)^{-1/2}P w(p)\|
  \le \tfrac12\|(s^2+M^2)^{1/2}(w'(p)-2w(p)/p)\|
      +\tfrac12 p^2\|(s^2+M^2)^{1/2}u'(p)\| ,                     \tag{4}
$$
其中 $P=\mathbf1_{|S|\ge3}$，$w(p)=\nu(p)Z_1,\ u(p)=\nu(1)Z_p,\ s=1+p$。第一项的测试为
$$
           h_p(x)=-ix e^{ipx}-2(1-e^{ipx})/p.
$$
其导数满足
$$
       |h'_p(x)-h'_p(0)|
       =|i(e^{ipx}-1)+p x e^{ipx}|
          \le C\min(p^2 x^2,|p x|).
$$
因此在 $0<|p|\le1/2$，按 (2) 分为 $|x|<1$、$1\le|x|<1/|p|$ 与余段，(3) 右侧为 $O(|p|^3)$。这里可先以有界差商代替参数导数，后用 $C_p|x|$ 上盖及 $\int x^2\,dm_1<\infty$ 在 (3) 送差商趋导数，此法直接给出闭型极限。第二项用[正则稿 (4)](regular.md) 中 $O(|p|^{-1/2})$ 的估计。低自旋按 $|J|\le2M$。由 $s$ 同一紧带及其下的质量权比较得到
$$
     \|J D_0^{-1}\nu(p)Z_1\|\le C |p|^{3/2} \qquad (|p|\le1/2).      \tag{5}
$$
$|p|\in[1/2,2]$ 只需 [正则稿](regular.md) 中的图估计。若 $s$ 靠近零，(4) 的左端仍控制 $J D_0^{-1}$，因 $(s^2+M^2)^{1/2}\le C D_0$。

在 $|p|\ge2$，有
$$
                      \|J D_0^{-1}\nu(p)Z_1\|\le C|p|^2 .           \tag{6}
$$
事实上 $\|w'(p)\|\le\|\Lambda Z_1\|$ 由 Cauchy，$\|M w'(p)\|\le C|p|$ 由 (3)。又 $\|w(p)\|\le C|p|^{1/2},\|Mw(p)\|\le C|p|^{3/2}$ 由 (2)–(3) 对 $\min(p^2 x^2,1)$ 及 $p^2\min(p^2 x^2,1)$ 积分。对 $u'$，参数微分的参考长度核给
$$
         \|\Lambda \partial_p Z_p\|\le C|p|^{-3/2},\qquad
         \|\kappa \partial_p Z_p\|\le C|p|^{-5/2}.
$$
故 $\|u'(p)\|\le C|p|^{-5/2}$。将[正则稿](regular.md#绕开真实应力余项求导)中 $\partial_p Z_p$ 的型估计用 $\Gamma\le C\kappa$，并用 $\|G(h) Z_p\|=O(|p|^{-3/2})$、$\|G(h)\partial_p Z_p\|=O(|p|^{-5/2})$，这里 $h=1-\cos x$ 或 $\sin x$，得 $\|M u'(p)\|\le C|p|^{-3/2}$。代入 (4) 右端至多 $C|p|$，乘回 $(s^2+M^2)^{1/2}/D_0\le C|p|$ 即证 (6)。

## 二次剖面的平滑截断

选光滑偶截断 $\chi$ 在 $[-1,1]$ 为一、支在 $[-2,2]$、取值在 $[0,1]$。令
$$
       f_R=f(x)\big(\chi(x/R)-\chi(Rx)\big),\qquad
       U_R=D_0G(f_R)Z_1 .
$$
$f_R$ 在零附近为零。由 (2)–(3) 在 $f_R$ 之差上求和得
$$
                     \|U-U_R\|\le C R^{-1/2}.                       \tag{7}
$$
确实，差的导数受 $C|x|$ 控制于小端 $|x|\le2/R$ 与大端 $|x|\ge R$，两端的 $x^2$ 积分皆为 $O(1/R)$。普通范数下由 $|G(f_R)|\le C\kappa$ 和 $\kappa Z_1\in\mathcal K$ 得强极限，$D_0$ 的闭性识别 (7)。

还有
$$
                         \|A U_R\|\le C\sqrt R.                     \tag{8}
$$
取二幂单位分割，每枚半径 $l$ 的环窗 $h_l$ 在长度 $l$ 尺度下为 $l^2$ 乘一组紧支、各阶导数统一有界的函数。只需 $l\asymp R^{-1}$ 到 $l\asymp R$。该窗的逆 Fourier 系数受 $C_N l^3(1+l|p|)^{-N}$ 控制。按 $h_l(0)=0$ 以 $\nu(p)$ 因子表示 $G(h_l)$。用 (5)–(6)，$J D_0^{-1} G(h_l)Z_1$ 的范数在 $l\ge1$ 至多 $C l^{1/2}$，$l\le1$ 至多常数。这些上盖相加为 $O(\sqrt R+\log R)$，即证。和式有限，亦可先在 $A$ 的有界谱带上做每步。

## 带符号矩

[双对易传递 (5)](transfer.md)给
$$
 \langle U_R,A U_R\rangle
    =\tfrac12\int (x f_R'(x)^2-(f_R^2)'(x))\,dm_1(x)
                      +\langle G(f_R')Z_1,G(f_R)Z_1\rangle .        \tag{9}
$$
首项在各侧恰为 $c x^2$ 形状的开段上**被积函数为零**。两个端环内由 $C |x|^3$ 控制，故由 (2) 得一致常数。第二项用 $|G(f_R')|^2\le C\kappa$、$|G(f_R)|\le C\kappa$，及 $\Lambda Z_1,\kappa Z_1$ 的范数，亦有一致上界。由 (7)–(8)，在 $|A|>R$ 上先用三角不等式得到 (1) 首行。将 (9) 换成 $U_R$ 上的谱截断矩只损失 $R^{-1}\|A U_R\|^2\le C$。再换为 $U$，额外损失至多
$$
                2\|A U_R\|\|U-U_R\|+R\|U-U_R\|^2\le C .
$$
这就是 (1) 第二行。

同一推导亦可用 $J/(p^2+M^2)$ 和 $D_p=(p^2+M^2)^{1/2}$ 处理任意固定 $p>0$，常数对正紧带一致。基准调和波换为 $Z_s$ 也成立，$s$ 在正紧带时只按尺度变换上游界。
