# 条带条件互信息的一阶倾斜读出有号双法向

**ising-c4-05 子研究，Lacia 的条件证明。** 采用[两条带积分式 (1)–(6)](integral.md)、[整表改动 (3)–(4)](coupling.md)、本端[伸缩通量 (1)、(4)、(6)](../energy/trace.md)、[镜奇消去 (1)](../energy/cancellation.md)及其候选输入。类似的两枚方孔读数见[同面双孔 (1)–(2)](../action/pair.md)。这里先固定带长，把给定带外记录后的**条件表本身**作一阶倾斜。

## 条件导数

令 $I,J$ 为一条固定平面直线上的有界正距区间，$U,V$ 为分别沿这两段、半宽 $d$ 的平面条带。给两带外真实记录 $o$ 后，沿用[积分稿](integral.md)的 $\rho_o,\rho_o^0,r_o$ 及 $C_d=C(X_{[d]})$。固定正高度有界紧支实读数 $F$，令 $u_F=E[F\mid\xi]$。在每枚 $o$ 上取
$$
     d\rho_{o,h}=\frac{e^{h u_F}}{E_{\rho_o}e^{h u_F}}\,d\rho_o,
           \qquad
     L_{d,o}(F;I,J)=\left.\partial_h I_{\rho_{o,h}}(U:V)\right|_{h=0}.
$$
两份边际都同样随倾斜改变。$o$ 的分布保持不动。若改用有界小 $h$ 下的权 $1+h F$ 在上侧实验中倾斜，给定真面后的相对权为 $1+h u_F$，故导数相同。则在 $L^1(\pi)$，
$$
 \boxed{\quad
         \frac{L_{d,o}(F;I,J)}{2 d^4 C_d^2}
              \longrightarrow
          \iint_{I\times J} k(y,z)c_F(y,z)\,
                             \mathcal M_H^I(dy)\mathcal M_H^J(dz).
          \quad}                                                    \tag{1}
$$
这里使用 03 的弧长标记。若把全部三维实验作统一倾斜后对新 $o$ 律求平均，还会有条件互信息与 $E[F\mid o]$ 的协方差，不能直接把该导数用于 (1)。

证明。固定 $o$ 后，
$$
               L_{d,o}=\operatorname{Cov}_{\rho_o}(u_F,\log r_o).
$$
确实对联合密度与两份边际的对数求导，在各自原分布下的得分均值为零，密度上下盖和 $u_F$ 有界允许逐项求导。由短带稿 (3) 的逐胞比较，在固定长度条带上
$$
               \|u_F-E_{\rho_o}u_F\|_{\infty,\rho_o}
                                     \le C_F d^{p-1}.
$$
原格望远镜后在固定 $d$ 传递，只需预测和其再投影。因 $r\log r=(r-1)+O((r-1)^2)$ 于统一密度区间，得
$$
   L_{d,o} =
        E_o^0[(r_o-1)u_F^\circ]
             +O_F\left(d^{p-1}E_o^0|r_o-1|^2\right).
$$
$r_o-1$ 对单侧函数正交，所以只保留 $u_F$ 的双侧中心化。由[积分稿 (2)](integral.md)，主项给 (1)，误差按同式两指标取零归一后在一次空间趋零。任意固定直线方向可由平面刚体协变搬运，参考磁窗变化在积分中消去。

## 恢复面积配对

以 $e_\theta=(\cos\theta,\sin\theta)$，$n_\theta=(-\sin\theta,\cos\theta)$，$0\le\theta<\pi$。在直线 $\ell_{\theta,h}=h n_\theta+\mathbb R e_\theta$ 上用弧长坐标 $s,v$，记 $y=h n_\theta+s e_\theta,\ z=h n_\theta+v e_\theta$。令 $B_{\theta,h}(ds\,dv)$ 表 (1) 右边先取底面期望所得的有号测度，在离对角的矩形上定义。对任意离开对角的连续紧支面积测试 $f(y,z)$，
$$
 \boxed{\quad
   \int_0^\pi\!\int_{\mathbb R}
        \iint |s-v|\,f(y,z)\, B_{\theta,h}(ds\,dv)\,dh\,d\theta
        =\iint f(y,z)\,Q_F(y,z)\,d^2y\,d^2z .
        \quad}                                                      \tag{2}
$$
各直线的读数只须先在固定的有限个互隔矩形上按 (1) 取限。连续测试在该范围按一致逼近传递，故 (2) 由条件互信息的导数确定。

具体在本端[双点核](../energy/kernel.md)的两个有限宽度近窗把 $k,c_F$ 换成相同比值，标记换成相应的平滑平方密度。此时两点单位密度相对弧长或面积是同一个确定函数。上述换元的 Jacobian 是 $|s-v|$，有序点对在忽略方向端点的零集后恰好被覆盖一次。对固定分离紧集，比值有确定上盖及连续版本，两个平方密度的期望乘积有统一上盖，由[点标记二阶界](../energy/measure.md)及分离相对混合。故可用 Fubini 及支配收敛。对每条线用[弧长变差稿 (4)](variation.md)所引的连续标记收敛，对二维面用[能量测度 (1)](../energy/measure.md)的收敛，随机核都可用固定网格逼近。得到 (2)。这一步规避了直接将仅按面面积给出的有号密度限制到一条指定直线。

## 迹的必要负号

取 $F$ 为高度 $a>0$ 处应力迹 $\Theta$ 的有界小壳代表。按[伸缩通量 (6)](../energy/trace.md)，用 (2) 先截两点支撑、避开对角，再取 $f(y,z)=|y-z|^2$ 撤去两项截断，得到
$$
  \boxed{\quad
    \int_0^\pi\!\int_{\mathbb R}
         \iint |s-v|^3\, B_{\theta,h}(ds\,dv)\,dh\,d\theta
         =-2\int_a^\infty
                   \left(2\pi\int_s^\infty r b_X(r)\,dr\right)ds
         \le0 .
        \quad}                                                      \tag{3}
$$
这里 $b_X$ 是伸缩通量稿的迹二点函数。截断在**每次先完成底面平均及 (2)** 后移除，绝对可积性只使用该次序下的[镜奇消去 (1)](../energy/cancellation.md)，不声称对原随机乘积先取绝对值仍可全空间积分。若该切线没有尺度律，(3) 严格为负。因此必有一组分离紧区间使 (1) 左边的平均极限严格为负。否则全部直线分离矩形给非负测度，(2) 左边对非负截断非负，矛盾。

**尚缺。** 这里将尺度律的障碍落实为固定外部观测导致的条带互信息负导数。互信息本身非负，不能据此判定导数。若所有实际切线均能排除 (3) 的严格负号，才可再接[全体切线选择](../../20261211-conformal-locality/light/selection.md)的其余候选输入推得完整 C。
