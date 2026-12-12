# 不切端点的偶自旋读数

Lacia，`ising-02`。模型为三维最近邻、单位耦合、精确临界、零场、无限体积自由态。采用[固定测试 (1)–(3)](fixed.md)的单条实际切线和全部候选输入。常数项另用[远位置稿 (5)–(6)](flux.md#整轴上的端点)中引用的 06 [全频式 (4)](../../20261211-c4-06-exterior-response/recovery/shear.md)、07 [两磁点 (1)](../../20261211-ising-c4-07-radial-comparison/global/line.md)及[反向单腿稿](../isolate/phase.md#先验证高频值)的两行换轴代数。二次角矩本身不需要常数项的核算。

## 结论

取 $y<z$ 在两枚有正距的有界窗口内，$r=z-y$，$\eta$ 为光滑紧支测试。用 $K_X(1)=1$，$D(r)=-K_X'(r)/2$。取 $M>0$ 为内部质量，$S$ 为静止自旋。置
$$
  u_\eta=b(0)=\int\eta(y,z)\zeta_{y,z}(Y)\,dY\,dy\,dz,\qquad
  B_R=\frac{2MS}{R^2+M^2},\qquad
  U_R^t=\frac{R^2}4\kappa(Z_R+Z_{-R}).
$$
这里 $u_\eta$ 没有截去线段的任何部分。$U_R^t$ 只用真实剪切的横反射偶行，即
$$
         U_R^t=\frac{R^2}2\,\kappa J_t[M^2/(M^2+R^2)] ,
$$
按正长度及调和近似理解，乘 $\kappa$ **以后**未必是纯自旋二。内积右线性，$\theta=2\beta-1<\tau<1/2$。有
$$
 \boxed{\begin{aligned}
   \langle u_\eta,U_R^t\rangle
       &=-\int\bar\eta\,rD(r)\,dy\,dz+O_\eta(R^{\tau-1/2}),\\
   \langle B_R^2 u_{\eta/r}, U_R^t\rangle
       &=-\int\bar\eta\,r\int_0^1 P_X(r,w)\,dw\,dy\,dz
                                +O_\eta(R^{\tau-1/2}).
 \end{aligned}}                                                       \tag{1}
$$
第二行与[固定测试 (3)](fixed.md)的极限相同。现在不含端点正则化、奇自旋或总横动量导数，角乘子为非负。两槽仍然不同。

更一般地，若 $h$ 是实偶光滑紧窗或偶多项式，则
$$
 \boxed{\begin{split}
    \langle h(B_R)u_\eta,U_R^t\rangle
      =\int\bar\eta\left[
           -rD(r)h(0)+r\int_0^r P_X(r,\ell/r)
            \partial_\ell^2\big[(1-\ell/r)h(\ell)\big]d\ell
                 \right]dy\,dz+O_{\eta,h}(R^{\tau-1/2}).
 \end{split}}                                                       \tag{2}
$$
$h$ 为多项式时直接在 $u_\eta$ 上作用，输出只需在质量一阶图的反对偶。$u_\eta$ 在每个正质量紧带都被横反射 $\mathfrak r$ 及 $\mathscr R(0)=(-1)^S\mathfrak r$ 保持，故只含偶整数自旋。

## 去掉端点窗

先取实 $\eta$，随后按反线性延拓。用固定稿的 $\chi$ 取左、右两端窗 $\chi(\ell),\chi(r-\ell)$。在 $k=0$ 处，后一波恰为 $\mathfrak r b_{\rm L}$。确实将每对磁点先按横轴反射，再平移 $y+z$，磁点次序交换，因严格类空而乘积不变，窗口交换。平移在 $k=0$ 无相位。这一步可在有限质量和总横动量紧带先用[点核光滑性](../../20261211-conformal-locality/shellflux/shift.md#真实两磁点的变换)，或将 $y+z$ 的依赖在紧盒作张量展开。取恒一窗给 $\mathfrak r u_\eta=u_\eta$。换轴不变性在正质量紧段传至 $k=0$，便有第二份反射。

其余波 $u_{\rm mid}=u_\eta-b_{\rm L}-\mathfrak r b_{\rm L}$ 与 $h(B_R)U_R^t$ 的配对为任意逆幂小。使用[固定稿 (4)–(6)](fixed.md#只截去一枚离两端都远的波)即可。具体 $X_0$ 在此波上有固定正下界，所需带外估计由[窄层 (6)](thin.md#后续所用的谱截断)在三项上分别成立，反射只将 $S$ 变号。短传播乘子的半径可取为小常数，故该证明中的 $L$ 可取正比 $R$。横反射保持 $U_R^t$ 并翻转 $B_R$，两端在实偶 $h$ 上完全同值。当 $h(0)=0$ 时，(2) 因而是固定稿 (2) 首式的两倍。

取 $h(\ell)=\ell^2$，则二阶导为 $2-6\ell/r$。因 $P_X(r,w)=P_X(r,1-w)$，
$$
             \int_0^1 (2-6w)P_X(r,w)\,dw=-\int_0^1P_X(r,w)\,dw .
$$
将 $\eta$ 换为 $\eta/r$ 即给 (1) 次式。不使用 $h(0)\ne0$ 情形或任何质量窗外推。

## 常数项

暂用未取横反射偶部的 $U_v=v^2\kappa Z_v/2$。换轴不变性及[单腿稿的两行计算](../isolate/phase.md#先验证高频值)给
$$
    \langle b(v),U_v\rangle=
       \langle b(v),N_v-v^2(M^2+v^2)^{-1} v_v\rangle .
$$
两端均为逐频率 $v>0$ 的负阶配对。对 $\theta<s<1/2$，$b(v)$ 在质量负 $s$ 阶，$v_v$ 及其有理倍数在正 $s$ 阶，故允许分拆。用 06 的 $\Phi$ 势，$\langle\zeta_{y,z}(v),v_v\rangle$ 的质量乘数是 $v^2$ 乘 $\overline\Phi$。确实偏振的两个系数给 $(v^2(v^2-m^2)+2v^2m^2)/(v^2+m^2)=v^2$。因此
$$
 \langle b(v),M^2(M^2+v^2)^{-1} v_v\rangle
       = v^2\int\bar\eta\int_0^r e^{iv\ell} h_v^*(r,\ell)d\ell\,dy\,dz ,
$$
其中 $h_v^*=r(\Pi_X(v;r,w)-2D(r)/r)/(2v^2)$，按[整轴式 (5)](flux.md#整轴上的端点)不另含端点分布。频率取值可先在 $Y$ 的支撑上加一枚恒一的紧窗。把上式与 07 的 $N_v-v_v$ 配对相加，恰得
$$
 \begin{split}
   \langle b(v),U_v\rangle=
     \int\bar\eta \left[\frac r2\int_0^r e^{iv\ell}\Pi_X(v;r,\ell/r)d\ell
                          -\frac{rD(r)}2(1+e^{ivr})\right]dy\,dz .
 \end{split}                                                         \tag{3}
$$
两个端点同号。第一项为 $O(v^{-2+\delta_+})$，$\delta_+=\beta-1/2$。由[单磁通量](flux.md#结论)的热积分及 06 全频稿 (5) 可用
$$
    C\int_0^\infty l^{1/2}(l^{\delta_-}+l^{\delta_+})e^{-c l}
      \int_0^{1/2} w^{-\delta_+/2}e^{-c w v^2/l}\,dw\,dl
$$
上盖，$\delta_->0$ 为磁下幂减去 $1/2$。内积分至多 $C(l/v^2)^{1-\delta_+/2}$。带 $e^{ivr}$ 的端点项在 $r$ 分部为任意逆幂小。

按[固定稿末节](fixed.md#应力输入与普通参数极限)，在 $v=R+R^a t$，$0<a<\tau-\theta$ 上磨光 (3) 后只留 $b_{\rm L}$，然后在 $U_v$ 上换回 $U_R$，误差 $O(R^{\tau-1/2})$。此处用的是该稿的 (1)，允许 $h=1$，不取其要求 $h(0)=0$ 的原剖面公式。实部即与 $U_R^t$ 配对。按上节把左右相加便得 (1) 首式。对 $h-h(0)$ 可先在固定稿的大谱段上取光滑紧支代表，区间外用[窄层尾](thin.md#后续所用的谱截断)，即得一般 (2)。

## 与 C 的关系

按[一阶符号](profile.md#缩窗和符号)列出的上游链，若每枚实际切线、每个非负实分离测试 $\eta$ 都满足
$$
            \limsup_{R\to\infty}
                  \Re\langle B_R^2 u_{\eta/r},U_R^t\rangle\ge0 ,
$$
则完整 C 成立。因 (1) 首式在非零非负测试上**严格负**，不能用零阶符号直接代替二阶。仅凭 $B_R^2\ge0$ 不给交叉读数的符号。
