# 局部递增检验的严格磁荷

固定一枚实际磁切线 $X$，按 $g(1)=1$ 计磁单位，平面记为 $P$，磁迹记为 $\xi$。采用 t13s 的[远端磁荷 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)、[接线混合](../../20261211-tangent-uniqueness/fk/mixing.md)、[偶表比较 (4)](../../20261211-tangent-uniqueness/fk/even.md)、[片迹 (1)–(2)](../../20261211-tangent-uniqueness/fk/subplane.md)及 05 的[清洁中转 (1)–(2)](../../20261211-ising-c4-05/relay.md)和全部候选前提。只用零场全格和在一个面方片上给定任意记录的原格。下页[单腿的单调性判据](order.md)用这里的严格性。

## 检验类

$E$ 是有界开面方片，$P_E$ 是以其全部精确磁迹为条件的期望。固定一条趋向 $X$ 的原格列。记 $\mathcal I_E$ 为如下检验的二次闭包。用只读 $E$ 对应格片的实递增函数，在与场、片迹的共同收敛下二次强收敛到该检验。递增按所有自旋的逐站序。强收敛也可说成在联合律极限下为极限场的函数，且二阶矩收敛。依片迹稿 (1) 及截断，极限确实只读 $\xi_E$。在同一列上可以同时用有限个这样的测试，因为各自的极限由同一场决定。

$\mathcal I_E$ 是凸锥，含常数、非负面窗及这些窗的递增有界光滑函数。还含 $P_E X(\psi)$，其中 $\psi\ge0$ 是上半空间光滑紧支体窗，由 FKG 及片迹稿 (2)。若 $D\subset E$ 是较小方片，则
$$
                        P_D\mathcal I_E\subset\mathcal I_D .        \tag{1}
$$
对格上递增函数用 FKG 得到递增预测。预测强收敛先对极限的光滑有界柱逼近用片迹稿 (2)，再用条件期望的二次收缩；无需逼近柱本身递增。对于极限的检验用闭包即可。

对 $H\in L^2(\xi_E)$ 用 $\ell_X(H)$ 表远端磁荷。取一枚非负光滑紧支体概率窗 $\rho$，以 $\rho_z$ 表平移。则
$$
 \ell_X(H)=\lim_{L\to\infty}\frac{E[H X(\rho_{L e_3})]}{K_X(L)},
                   \qquad K_X(L)=g(L)^2 .                           \tag{2}
$$
不依赖固定窗、方向和有限平移。若 $E$ 半宽 $s$，则 $|\ell_X(H)|\le C\|H\|_1/g(s)$，并有远端稿的统一幂误差（以轴距二点代替其分母另付 $O(1/L)$ 的相对误差）。该稿应用到面迹时，先取有限个面窗的连续柱函数，作窄体层逼近，固定 $L$ 由二次收敛传配对，误差上盖仍按支持盒和一次范数计算。再作二次逼近，故 (2) 及上盖成立。$\ell_X(\xi(f))=\int f$。

## 严格性

若 $H$ 只读 $E$ 且满足
$$
       H\in L^2,\qquad E[H G]\ge0\quad(G\in\mathcal I_E),
$$
则
$$
             \boxed{\quad H\ne0\ \Longrightarrow\ \ell_X(H)>0 .\quad}   \tag{3}
$$
这里允许 $H$ 自身没有任何逐样本单调性。常数测试给 $EH=0$。

证明还给一族具体的递增测试。对上半空间任意固定非负光滑紧支概率密度 $\psi$，有 $c=c(E,\psi)>0$，使对一切充分大的 $L$，
$$
      P_E\left(X(\rho_{L e_3})/K_X(L)-c X(\psi)\right)\in\mathcal I_E .
                                                                    \tag{4}
$$
一旦有 (4)，取极限得
$$
        \ell_X(H)\ge c E[H X(\psi)]\ge0 .
$$
若 $\ell_X(H)=0$，则用窄层趋面，得 $E[H\xi(f)]=0$ 对全部非负光滑紧支 $f$ 成立。对任意这些窗的有界光滑柱函数 $\Psi$，只要一阶导数有界，就可用充分大的 $C$ 使 $C\sum_j \xi(f_j)\pm\Psi$ 都递增。在 $E$ 内测试，给 $E[H\Psi]=0$。这样的柱函数稠密，证 (3)。

## 清洁外部的统一下盖

证明 (4) 时先留在原格。写 $R$ 为单位长度的格数，$g_n$ 为原格轴距二点的平方根，$q_n=g_n^2$，$G$ 是原格二点；用 $\mathbb E_\eta,\Gamma_\eta$ 表给出方片任意全图样 $\eta$ 后的期望、协方差。先取 $E$ 包在半宽 $bR$ 的中心盒，$b\ge1$ 固定。取 $W$ 充分大于 $b$，稍后固定，$w$ 位于 $W R e_3$ 近旁固定小比例的盒中，$z$ 位于 $L R e_3$ 近旁同样的盒中，$L\gg W$。则
$$
                 \Gamma_\eta(\sigma_w,\sigma_z)
                            \ge c q_{\lfloor LR\rfloor}            \tag{5}
$$
对所有图样一致。需要这个逐表结论，因为 (4) 最终逐次翻转底面的一个站。

具体取分隔 $z$ 与内端的盒壁 $\partial Q_{3WR}$，先将 $\sigma_z$ 换成给出壁记录后的预测。其上确界至多 $C q_{\lfloor LR\rfloor}/g_{\lfloor WR\rfloor}$，这是[远端磁荷 (2)](../../20261211-tangent-uniqueness/transport/charge.md)对所有壁图样指示函数的同一上盖。再将 $\sigma_w$ 换成离自己 $c W R$ 的小盒壁预测，上确界 $C g_{\lfloor WR\rfloor}$。两次都不改变给出 $E$ 后的乘积期望，因为所用两层壁互隔，且近盒与 $E$ 分离。两份预测之积翻号偶，仅读距 $E$ 至少 $c W R$ 的资料。由偶表比较及接线臂，
$$
 \left|\mathbb E_\eta[\sigma_w\sigma_z]-G(w,z)\right|
       \le C q_{\lfloor LR\rfloor}
                       q_{\lfloor WR\rfloor}/q_{\lfloor bR\rfloor}.
$$
可先把内端图样与其整体翻号合并，对偶测试的期望无影响。两份单点均值之积也有同一上盖，用远端磁荷分别测 $w,z$，内端取 $E$ 图样。$G(w,z)\gtrsim q_{\lfloor LR\rfloor}$，按滑动幂取 $W/b$ 充分大，即得 (5)。

## 逐站翻转

只留 $E$ 中一枚站 $i$ 暂不给定，记此时的条件协方差为 $\Gamma$。由全协方差公式、(5) 和条件磁化对保留站的单调性，仍有 $\Gamma(\sigma_w,\sigma_z)\ge c q_{\lfloor LR\rfloor}$。以 $w$ 为中心取半宽 $c W R$ 的清洁中转盒，05 中转给
$$
   \Gamma(\sigma_i,\sigma_z)\ge
       c \Gamma(\sigma_i,\sigma_w)
                     q_{\lfloor LR\rfloor}/q_{\lfloor WR\rfloor}.
$$
对任何 $v/R\in\operatorname{supp}\psi$，从 $w$ 到 $v$ 可在上半空间用固定步数的清洁盒链，故 $\Gamma(\sigma_i,\sigma_w)\ge c_{E,\psi,W}\Gamma(\sigma_i,\sigma_v)$。含实场时用中转稿 (2)。$\sigma_i$ 为二值变量，除以同一份翻转概率因子即得
$$
       \Delta_i\mathbb E_\eta \sigma_z
          \ge c_{E,\psi}\frac{q_{\lfloor LR\rfloor}}{q_R}
                        \Delta_i\mathbb E_\eta \sigma_v ,
$$
$\Delta_i$ 表图样第 $i$ 站由负改正的期望增量，已把固定 $W$ 吸收入常数。两端分别按非负窗取平均，离散概率质量可归一到一。故以格上 $q_{\lfloor LR\rfloor}/q_R$ 代 $K_X(L)$ 的 (4) 是递增格片函数。固定 $L$ 取格极限，用片迹稿 (2) 及固定比二点传递，即为 (4)。

以上也表明，使用 (3) 只须检验 $\mathcal I_E$ 中有限窗的递增柱函数、$P_E X(\psi)$ 和 (4) 的递增差，按任意固定 $\psi$ 及充分大 $L$。本页没有把任意递增格函数的极限直接认作递增光滑面柱的闭包。
