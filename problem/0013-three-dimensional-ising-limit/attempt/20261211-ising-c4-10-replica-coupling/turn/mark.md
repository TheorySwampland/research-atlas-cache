# 只留颜色也达到全部奇部的量级

ising-max-10，Lacia。采用[图案整表 (1)–(3)](physical.md)（951cdeb0）、[一枚色标 (1)–(3)](anchor.md)（86bf3caf，热斜率稿 Git blob 216218b3）、[格点应力 (1)](insert.md)（4f488349）、[基本方格 (1)–(4)](face.md)（c8bc4c21）及各自候选输入。条件始终是 $\mathcal J_{e,f}$，没有额外条件于两条路在近盒的具体接法。

## 先选一个固定窗

以根方格中心为坐标原点，$c_u=\sigma_u\sigma_{\theta_1u}$ 是第一镜类型，正号表 $S$。选一枚非零非负光滑窗 $\psi$，支在 $\{x_1,x_2>0,\ |x|_\infty<1\}$ 内紧集。令
$$
   J_r=\frac1{r^3 q_r}\sum_u\psi(u/r)(c_u-c_{\theta_2u}),\qquad
              W_r=\max(-D,\min(D,J_r)).
$$
求和按中心平移后的实际格点。$D$ 可取任意充分大的固定常数。写 $\omega_r^{\rm col}$ 为奇表 $\omega_r$ 只留类型的边际。则
$$
    \boxed{\quad
       \omega_r(W_r)\asymp\|\omega_r^{\rm col}\|_1
                 \asymp\|\omega_r\|_1\asymp b_r/k_r .
            \quad}                                                  \tag{1}
$$
这里第一个值严格正，比较在充分大 $r$ 成立，截断 $D$ 固定。特别 $k_r/b_r$ 趋零时，$\omega_r$ 确实不能作全半格上总变差有限的有号测度。

## 截断费用

在无条件原格，$E J_r^2\le C_\psi$。拆窗至第一侧各小盒与镜像分开，用分离相对密度上盖，余下独立两块的最坏核为磁二点平方，$4\beta<3$；这是色标稿中同位窗的计算。若需多枚小盒，用有限项 Cauchy 合并。由图案整表稿 (3) 的加权式，
$$
                 \sum_a |J_r(a)|^2 |\omega_r(a)|
                             \le C_\psi b_r/k_r .                   \tag{2}
$$
确实局部双臂只保留至 $c_\psi r$，取 $c_\psi$ 小到与窗有足够分隔，相对混合给带 $|J_r|^2$ 的局部双臂期望至多 $C_\psi b_r$。$J_r^2$ 在第二镜下不变，故可对奇投影作同一总和上盖。再用该稿最后一节的条件平滑和 $\ell$ 上盖即得 (2)。于是 $D^{-1} C_\psi b_r/k_r$ 足付 $\omega_r$ 的截断误差。

## 未截断的严格下盖

先把 $r$ 取为磁切线实现列。对固定充分大的整数 $N$，以未截断的 $h J_r$ 作一端，另一端用 $U$。由图案整表稿的双镜逼近（权 $|J_r|$ 的费用由 (2) 前同一计算），
$$
 \left| k_r r\lambda_r\,\omega_r(J_r)
      - k_r r\lambda_r\frac{E[h J_r\,\tau_{Nr e_3}U]}{k_{Nr}^2}
 \right|\le C_\psi N^{-\gamma}.                                    \tag{3}
$$
注意这里 $r\lambda_r\asymp1/b_r$。固定 $N$ 时 $k_{Nr}^2/k_r^2\to t_X(N)/t_X(1)$。将 $h$ 乘 $r\lambda_r$ 读成 $V=\partial_1\mathcal E(0)$，远端除 $k_r$ 按格点应力稿读取，色标按分离磁点读取。式 (3) 第二项的极限为
$$
           \sqrt{t_X(1)}
             \,\frac{\langle T_{12}(N e_3)\,V J(\psi)\rangle}{t_X(N)},
       \qquad J(\psi)=\int\psi(w)J(w)\,dw .
$$
$N\to\infty$ 时按双镜应力首项趋
$\sqrt{t_X(1)}\,\ell_{12,X}(V J(\psi))>0$，由色标稿。故 $k_r r\lambda_r\omega_r(J_r)$ 在该实现列趋这一正数。任意反设列都可取一枚实际切线，故共同下盖成立。然后按 (2) 取 $D$ 足够大，证 (1)。

## 条件图的检验

令 $r=r(R)$ 是任意预先固定的整数列，$r\to\infty,\ r/R\to0$，$z=R(e_2+e_3)$。取两份相同的 $W_r$ 或只看全表的双奇部，则
$$
 \boxed{\begin{aligned}
       \text{完整 C}
       &\ \Longleftrightarrow\
              \|(\mathsf o\otimes\mathsf o)\pi_z^r\|_1=o(d_{r,R}^2)\\
       &\ \Longleftrightarrow\
           \liminf_R d_{r,R}^{-2} E_{\pi_z^r}[W_r\otimes W_r]\ge0 .
 \end{aligned}}                                                     \tag{4}
$$
第一行也可在只留两端颜色后使用。由图案整表稿 (1)，两式的主量分别为 $(|L|/H)\|\omega_r\|_1^2$ 和 $(L/H)\omega_r(W_r)^2$，余量均 $o(d_{r,R}^2)$。再由 (1)、$H\asymp b_R^2$ 和方格判据即得。若 C 失败，**同一条**原格实现列在对角上使第二个读数有严格负的上极限，对任何上述观察半径均成立。反过来只需选一列半径取得有号下盖。未对 $W_r$ 单独减去条件均值。
