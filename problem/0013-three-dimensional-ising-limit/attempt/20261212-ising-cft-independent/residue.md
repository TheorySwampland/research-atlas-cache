# 垂直对角矩阵元在水平方向的双极点

使用[连通对角 (1)–(4)](diagonal.md)及[正交点 (1)–(3)](perpendicular.md)。定义
$$
      D_p(X)=\int_{\mathbb R^2} H_p(t,(X,y))\,dt\,dy,\qquad
      \widehat D_p(w)=\int_{\mathbb R} e^{wX} D_p(X)\,dX .
$$
小复 $p$ 一致，$\widehat D_p(w)$ 在 $|\operatorname{Re}w|$ 充分小时绝对收敛。则有 $\eta>0$ 和小球中全纯的 $b(p)$，使对实 $X\ge 1$，
$$
     \boxed{\quad
        D_p(X)=e^{-mX}\left[
           -\frac{M_m^2\,\mathfrak a(i p_x)}
                           {8m^2\omega_p Z}\,X+b(p)\right]
                              +O(e^{-(m+\eta)X}).
                   \quad}
 \tag{1}
$$
$H_p$ 由原累积量取正号，$\mathfrak a$ 则按负累积量截肢。这里 $X$ 为长方向间隔。

## 先只取垂直的两个外极点

令 $P_v=(v,i p_x,i p_y)$，$Q_w=(0,w,0)$。对四窗变换
$$
              \widehat U_f(P_v,-P_v,Q_w,-Q_w)
$$
先在零附近做绝对积分，第四窗中心置零。先证明
$$
          \left.(\omega_p^2-v^2)^2\widehat U_f\right|_{v=\omega_p}
                              = 2\omega_p Z M_m^2\,\widehat D_p(w)
 \tag{2}
$$
对 $w$ 小成立。左边指相应亚纯延拓中消去两根后的值。把第三窗置于 $(t,\xi)$。$t\ge0$ 且第一窗在它以后、第二窗在零以前时，时间差为 $s_1,t,s_2$，垂直权为 $e^{v(s_1+s_2+t)}$，两外窗的横向积分正是[对角稿](diagonal.md)的 $F_p$。$t<0$ 的主顺序将两内窗整体平移并交换，外窗的共同横移相位消去，同一个定义适用。由该稿末节的四项分解，两间隔的 Laplace 变换只有同时取主项时才有二重极点。该项在乘以 $(\omega_p-v)^2$ 后取值为 $a_p\widehat D_p(w)$。换成本页的二次因子时多出 $4\omega_p^2$，得 (2)。

说明其它顺序。沿任一中心顺序写三个非负间隔。垂直增长至多为 $\operatorname{Re}v$ 乘第一、二窗之间的间隔之和。中间间隔总有 $2m$ 的指数支付，外间隔只有当最早者为第二窗或最晚者为第一窗时有正的 $v$ 权。这种情形在余下顺序中至多出现一次。若没有，按[对角 (3)–(4)](diagonal.md)的不去壳上盖和小比例纯横向上盖即可。若有，则在这一枚时间变量上用[单侧余项分解](diagonal.md#两侧分别消去余项)。它仍是参与 $p$ 变换的外窗，因此对应的去壳算子仍为 $\omega_p^2-\partial_s^2$。其余间隔的光滑窗不动，整体时间平移可按不动的第四窗为基准。得到至多一枚极点，余下变量在小 $p,w$ 有固定绝对积分余量。所有分解在起初的 $v$ 小域由绝对积分得到，所以与从该域沿 $v$ 延拓到 $\omega_p$ 的变换相符。

## 水平矩的竖直管

用[正交点稿](perpendicular.md)的 $\mathcal W,D,D_1$。由 (2) 及分部积分，置 $P=P_{\omega_p}$，有
$$
 \widehat D_p(w)=
    \frac{\mathcal W(P,-P,Q_w,-Q_w)}
      {2\omega_p Z M_m^2 D_1(m^2)^2
                         (m^2-w^2)^2 D_1(w^2)^2}.
 \tag{3}
$$
先在小 $w$ 附近证明：从 $\operatorname{Re}v$ 近零走到 $m$，去壳变换的绝对域由直径余量及凸性覆盖，再保留小复邻域。左边的取值由 (2) 已确定。式 (3) 给出 $0\le\operatorname{Re} w\le m+\eta$ 的延拓。确实在 $p=0$、实 $0\le w\le m$ 用[正交权及其凸包](perpendicular.md)，余量一致。再选 $\eta>0$ 及 $p$ 小球，且 $m+\eta$ 严格小于其它单磁根。整个闭竖直带都可用，$|\operatorname{Im}w|\to\infty$ 时任意次反幂下降，见[该稿对位置导数的估计](perpendicular.md#核对角度余量)。这里未在任意大虚部除掉可能有零点的磁窗变换。

定 $w=m$，由[正交点 (2)](perpendicular.md)得
$$
           \lim_{w\to m}(m^2-w^2)^2 \widehat D_p(w)
                         =-\frac{M_m^2\mathfrak a(i p_x)}
                                            {2\omega_p Z}.
 \tag{4}
$$
所以 $(m-w)^{-2}$ 的系数是 (4) 除以 $4m^2$。按 $e^{-wX}$ 反演，将路径从虚轴移至 $m+\eta$。对 $X>0$，$(m-w)^{-2}$ 给 $X e^{-mX}$，$(m-w)^{-1}$ 给 $e^{-mX}$，闭带的下降给余项。$D_p(X)$ 连续由光滑窗及[对角 (2)](diagonal.md)支配。由此证 (1)。
