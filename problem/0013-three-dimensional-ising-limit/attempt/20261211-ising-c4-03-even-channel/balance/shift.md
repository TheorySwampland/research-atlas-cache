# 角振荡在正反二次相位后的自旋位移

本端 ising-03，Lacia。条件稿，2026-12-12 UTC。取[强导数与两生成元 (1)–(4)](chirp.md)、[正反向 (3)](reverse.md)及各自候选输入。仍在二原子分支，假定 $H_\pm$ 有局部普通代表。本文 $F$ 固定为开坐标光滑紧窗，$u=FZ$，$u_n=e^{in\theta}u$。$n$ 可取实数。$M$ 为内部质量，$S$ 为静止自旋，$J=MS$。

## 结论

用 $s=\pm1$ 表符号，令
$$
   U_R^s=e^{-is\pi/4}e^{isR M^2}\mathcal U_{2R} e^{isR\Lambda^2},
      \qquad
   Y(u)=F(R_\theta-\mathcal T/\lambda),\quad
   B_\theta u=i(F_\theta Z+F R_\lambda).
$$
任取 $\chi\in C_c^\infty(0,\infty)$ 在 $F$ 的长度支撑附近为一。则对 $R\ge1$ 一致有
$$
 \boxed{\begin{aligned}
   \|(M U_R^s-U_R^s\Lambda)u_n\|+
               \|(1-\chi(M))U_R^s u_n\|&\lesssim R^{-1},\\
   \|(S+s n)\chi(M)U_R^s u_n\|&\lesssim 1+|n|/R.
 \end{aligned}}                                                     \tag{1}
$$
常数只依赖所测窗和局部模型。在 $R\to\infty,\ |n|\le C R$ 时，还有普通范数中的一阶式
$$
 \boxed{\quad
      (S+s n)\chi(M)U_R^s u_n
       = U_R^s e^{in\theta}
              \left(sB_\theta u+\frac{i n}{2R\lambda}Y(u)\right)
                                                        +o(1).
        \quad}                                                       \tag{2}
$$
因而在任意 $n/R\to\gamma$ 的列上，自旋偏离 $-sn$ 的二阶矩在所测质量窗内的极限为 $\|sB_\theta u+i\gamma Y(u)/(2\lambda)\|^2$。这里保留 $Y(u)$ 的完整向量，包括 $c$ 的乘子循环方向之外的分量。

## 质量平方根的展开

令 $P_R=(U_R^s)^* M U_R^s$，暂略符号 $s$。由强导数稿 (2)，
$$
       (P_R^2-\Lambda^2)u_n
                =e^{in\theta}
                     \left(\frac{is}R(D-T)u+\frac{M^2u}{4R^2}\right).
                                                                    \tag{3}
$$
这里质量平方只微分长度，故右边常数完全不付 $n$。同样的等式适用于 $e^{-q\Lambda}u_n$，$q\ge0$，括号中两枚固定向量换成相应输入后的范数乘 $R$ 受 $C(1+q)^2 e^{-cq}$ 上盖，因有长度正下界。直接在图中分部有
$$
       (P_R-\Lambda)u_n
         =\int_0^\infty e^{-qP_R}
                     (P_R^2-\Lambda^2)e^{-q\Lambda}u_n\,dq .         \tag{4}
$$
确实对 $e^{-qP_R}(P_R-\Lambda)e^{-q\Lambda}u_n$ 求导，两交叉项消去。微分在 $q>0$ 可用 (3) 的算子域和平方根图连续性，在零点以右极限读。无穷端消失，因 $\|P_R e^{-q\Lambda}u_n\|^2$ 可用 (3) 后的同一上盖。得 (1) 中第一项。

对第二项，可直接对 $(1+P_R^2)^{-1}$ 用 (3)。更具体，令 $g$ 是常数加正紧支光滑函数，则
$$
           \|(g(P_R)-g(\Lambda))u_n\|\lesssim_g 1/R .
$$
将 $g(\sqrt t)$ 平滑延拓到全轴，扣常数后紧支。对 $e^{i\tau P_R^2}-e^{i\tau\Lambda^2}$ 以变参数法作用在 $u_n$ 上，(3) 用于 $e^{it\Lambda^2}u_n$，给 $C|\tau|(1+|\tau|)^2/R$，再按 Fourier 系数积分即可。

在 $|n|\le C R$ 时，为将 (4) 乘 $R$ 后取极限，另需对二原子谱上任一紧片内的固定普通向量 $y$ 使用
$$
      \|g(P_R)e^{in\theta}y-e^{in\theta}g(\Lambda)y\|\to0
                         \qquad (g\in C_b[0,\infty)).
                                                                    \tag{5}
$$
可用强导数稿 (1) 的证明，在 $e^{isR\kappa+in\theta}$ 中以 $R$ 为大参数，在支撑上把相位写成 $R P$。$P$ 为径向截断的 $s\lambda^2$ 加 $(n/R)\Theta$，$\Theta$ 用全谱光滑读数恢复 $\theta$。因在二原子面上 $\Gamma(\Theta,\Theta)=0$，故 $\Gamma(P,P)=4\lambda^2$ 在所测支撑成立。移动图的乘子界一致，而一次对易子是两枚固定图对偶的有界线性组合。严谨地，在其余谱也需先除以 $1+\Gamma(P,P)/4$。可让 $n/R$ 沿任意子列再取收敛子列，用极限相位的 $1+\Gamma/4$ 乘固定图测试得到普通稠密族，余差由 $\Gamma$ 的一致收敛控制。于是在紧片上的预解式极限与 $(1+\Lambda^2)^{-1}$ 相同，连续演算给 (5)。

把 (5) 用于 (4) 中 (3) 的固定系数，按指数上盖取积分极限，得
$$
 \begin{aligned}
  R(P_R-\Lambda)u_n
      &=i s e^{in\theta}\int_0^\infty
                  e^{-q\Lambda}(D-T)e^{-q\Lambda}u\,dq+o(1)\\
      &=-\frac{is}2\, e^{in\theta}
                  \left((F_\lambda-F/\lambda)Z+
                                      (F/\lambda)\mathcal T\right)+o(1).
 \end{aligned}                                                       \tag{6}
$$
末步用 $D=-\lambda\partial_\lambda-1/2$，积分给 $(D-T+1/2)u/(2\lambda)$。

## 两个一阶项相消

由正反向稿 (3) 和开坐标公式，
$$
 \begin{aligned}
     (U_R^s)^*J U_R^s u_n
       =e^{in\theta}\left[
          -s n\lambda u+s\lambda B_\theta u+\frac{Ju}{2R}
             +\frac{in}{2R}\big((F_\lambda-F/\lambda)Z+F R_\theta\big)
                         \right].
 \end{aligned}
$$
加 $s n P_R u_n$ 后用 (4) 的粗界，得 $O(1+|n|/R)$ 的普通范数上盖。左乘 $g(P_R)$，其中 $g(m)=\chi(m)/m$，给 (1) 第二行。若 $|n|\le CR$，改用 (6) 时含 $F_\lambda-F/\lambda$ 的两项恰好抵消。再用 (5) 读出 $\chi(\lambda)/\lambda$ 即得 (2)。

特别对任何 $R,|n|$ 同时趋于无穷的列，$U_R^+u_n$ 和 $U_R^-u_n$ 的内积趋零。由 (1)，先去掉质量窗外的 $O(R^{-1})$，两向量在自旋偏离各自中心超过 $|n|/2$ 的部分范数都为 $O(1/|n|+1/R)$。两个保留带不相交，于是结论成立。这里没有对自旋零行或低质量逃逸作额外假定。

**状态。** 这给角振荡与二次相位在同一尺度时的偏移量，仍未由此排除 $B>0$。
