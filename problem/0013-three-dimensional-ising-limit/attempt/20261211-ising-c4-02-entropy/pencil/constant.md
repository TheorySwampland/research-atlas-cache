# 零次角矩的逐频率值与两端不等权

ising-02，Lacia。取[偶自旋读数](../front/even.md)的三维临界 Ising 模型、实际切线 $X$ 及规范。输入只用[远位置 (5)–(6)](../front/flux.md#整轴上的端点)的整轴分布、[角剖面 (6)](../front/profile.md#端点的仿射扣除)、[单腿稿的半圆代换与图收敛](../isolate/phase.md#先验证高频值)及相应候选前提。以下不使用 $B_R$ 的逼近、有限传播的自旋幂域或对 $R$ 磨光。

## 逐频率公式

用 $b_H(k)$ 表示[端点稿](../front/mode.md)内以 $e^{-ik\ell}H(\ell)$ 作测试的负阶内部波，$H$ 在 $[0,\sup r]$ 邻域光滑。写 $r=z-y,\ \ell=Y-y,\ \kappa=\Lambda^2,\ U_R=R^2\kappa Z_R/2$，令
$$
         f_r(\ell)=\ell(r-\ell)e^{ik\ell}\overline{H(\ell)} .
$$
则对 $R>0$ 和 $k\in\mathbb R$，内积右线性，
$$
 \boxed{\begin{split}
   \langle b_H(k),U_R\rangle
     =\int\bar\eta\left[-\frac{rD(r)}2
                   \left(\overline{H(0)}+e^{ikr}\overline{H(r)}\right)
          -\frac r4\int_0^r\Pi_X(R;r,\ell/r)
                          (\partial_\ell-iR)^2 f_r(\ell)\,d\ell
                          \right]dy\,dz .
 \end{split}}                                                       \tag{1}
$$
这里 $D(r)=-K_X'(r)/2$。取 $H=1$，$k=R$ 便是偶自旋 (3)。取 $H=1$，$k=0$，用 $\Pi_X(R;r,w)=\Pi_X(R;r,1-w)$，得
$$
 \boxed{\quad
   \langle u_\eta,U_R^t\rangle
      =\int\bar\eta\left[-rD(r)+
          \frac r4\int_0^r (2+R^2\ell(r-\ell))
                     \Pi_X(R;r,\ell/r)d\ell\right]dy\,dz .
       \quad}                                                       \tag{2}
$$
$u_\eta=b(0)$，$U_R^t=(U_R+U_{-R})/2$。第二项为 $O_\eta(R^{-2+\delta_+})$，$\delta_+=\beta-1/2$。所以零次偶读数的误差还可较[角矩修正 (2)](correction.md)针对消零窗的误差更小。这里仅估绝对值，未使用通量在每个 $(R,r,w)$ 上有符号。

## 核算

把 $\kappa$ 移至第一槽，在双磁波上用 $\ell(r-\ell)$ 替换。说明正规化。以正长度真窗覆盖 $0\le\Lambda\le\sup r$，使用 $Z^{(e)}=J_t H_0(eM)$ 及 $v_R$，后者在质量正 $s$ 阶，$2\beta-1<s<1/2$。$\kappa(Z^{(e)}-v_R)$ 乘此窗趋于相应截断的 $\kappa Z_R$，由单腿稿就在正 $s$ 阶成立。对 $\kappa Z_R$ 的配对可加入该窗，因为双磁波支撑在该长度范围，半圆代换采用真长度的光滑函数演算。于是 (1) 左边为
$$
      \frac{R^2}2\int\bar\eta
           \left\langle A_r-V_{-R}, f_r\right\rangle_{\rm dist}dy\,dz ,
$$
其中 $A_r$ 来自角剖面 (6)，$V_{-R}=\langle\zeta_{y,z}(Y),v_R\rangle$。这里 $f_r$ 在两端为零，允许把 $Z^{(e)}$ 一项用 $A_r$ 代替。按远位置稿的全轴等式，$I_r=\mathbf1_{0<\ell<r}$，
$$
   A_r-V_{-R}
      =D(r)I_r-\tfrac{rD(r)}2(\delta_0+\delta_r)
          -(\partial_\ell+iR)^2\left[
                  I_r\frac r{2R^2}\left(\Pi_X(R;r,\ell/r)-
                                             \frac{2D(r)}r\right)\right].
$$
分布对测试线性，故最后一项在测试上给 $(\partial_\ell-iR)^2$。两端的 $\delta$ 都被消灭。常数项 $2D/r$ 的 $-R^2 f_r$ 抵掉 $D I_r$，一次导数积分为零，剩下 $D(r)(f_r'(r)-f_r'(0))/2$。这就是 (1)。

## 左端与短层

若 $\chi$ 是固定的实左端窗、$n\ge0$ 是整数、$H(\ell)=\ell^n\chi(\ell)$，则对 $|k|\le C_0R$，
$$
 \begin{aligned}
   \langle b_\chi(k),U_R\rangle
     &=-\tfrac12\int\bar\eta\,rD(r)\,dy\,dz+O(R^{-1+\delta_+}),\\
   \langle b_{\ell^n\chi}(k),U_R\rangle
     &=O_n(R^{-2n+\delta_+}) \qquad(n\ge1).
 \end{aligned}                                                      \tag{3}
$$
确实按[修正 (4)](correction.md#两枚剪切行)的热积分直接在 $w\le1/2$ 多插入 $w^j$，有
$$
     \int_0^{r/2} \ell^j|\Pi_X(R;r,\ell/r)|d\ell
                                  \lesssim_j R^{-2-2j+\delta_+}.
$$
右半段以 $r-\ell$ 替换。给 (2) 的误差只需 $j=0,1$。在 (1) 中对 $e^{ik\ell}$ 和 $-iR$ 合并为 $i(k-R)$，得到 (3)。若 $n=0$、$\eta$ 实，则取实部的误差是 $O(R^{-2+\delta_+})$，因为端点常数为实，而一次导数项的实部还多 $\sin(k\ell)$，受 $C R\ell$ 控制。

这给 $R^2 b_{\rm L,1}$ 在 $h=1$ 处与 $U_R$ 的配对上盖 $O(R^{\delta_+})$。含 $h(B_R)$ 时不能直接将 $\kappa$ 移到第一槽，式 (1) 没有提供这一步。底稿的 Git blob 短号见[修正稿末节](correction.md#版本)，所读单腿稿为 4da427efce18。
