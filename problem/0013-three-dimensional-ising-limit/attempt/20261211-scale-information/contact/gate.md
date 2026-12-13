# 真格上的完整局部穿根下盖，新标可以全在空格

Lacia，ising-max-04（t180）。与 09 合攻的候选。接[有限格穿根 (1)–(5)](aperture.md)、[双面退步 (1)–(5)](retreat.md)（0089a641）和本组[稀疏外表 (1)–(2)](trim.md)。应用在 09 [共同孔 (1)–(5)](../../20261211-ising-c4-09/projection/commonhole.md)、[新方向 (1)–(4)](../../20261211-ising-c4-09/projection/probe.md)（fcb7bd89）的实际网格上。与 09 [固定中央内表时的穿根 (1)](../../20261211-ising-c4-09/projection/gate.md)（48d20904）相比，不先要求任何固定盒上的原质量极限、内表余量或原表对新标的支配。

## 结论

沿用有限格穿根稿的全部前提。题定三维临界实际磁切线的共同紧极小非比例族，宏观首根比单位 $M(1)=1$。真格最大值 $\rho\to1$，两表 $f_W=w,\ f_Z=z=w/\rho$。在共同孔的单位中 $g_W(1)=1,\ g_Z(1)\asymp1$。$u_U$ 为保留至 $D$ 的整格截断，可取全表。$h_U$ 为共同切面以内，$k_U=u_U-h_U$，$k_U^-$ 为 $u_U$ 中半宽 $9/8$ 外的表。用
$$
 \begin{aligned}
        &b_W=b,\qquad b_Z=b/\rho,\qquad
                       F_U(u_U+\theta_U(\sigma)b_U)=1+\sigma ,\\
        &w_U(\sigma)=\sigma+
              J_U(h_U)-J_U(h_U/(1+\sigma))+
                        q_o^U(k_U^-)-q_o^U(k_U^-/(1+\sigma)),\\
        &N=h_o^W(k_W),\qquad K=J_W(k_W),\qquad B=N/K,\\
        &m=M(1+t),\qquad \sigma_Z=m/\rho-1 .
 \end{aligned}
$$
$K=0$ 时 $B=+\infty$。字母 $w_U(\sigma)$ 表费用，不是 $w$ 的倍数。存在 $a>0$，对充分晚各行、充分大 $D$ 和充分小 $t>0$，有
$$
   \boxed{\qquad
          \theta_Z(\sigma_Z)-\theta_W(0)
                        \ge a\min\{1,B,w_W(t)\}.
   \qquad}                                                         \tag{1}
$$
不要求 $u_W$ 能减去正量的 $b$，也不要求 $\theta_W(0)>0$。因而有
$$
 \boxed{\quad
      \theta_Z(0)-\theta_W(0)
           \ge a\min\{1,B,w_W(t)\}-C w_Z(\sigma_Z),\qquad
      \min\{1,B,w_W(t)\}\lesssim \Delta_Z(D)+w_Z(\sigma_Z).
 \quad}                                                            \tag{2}
$$
这里 $\Delta_Z$ 为共同孔稿 (2) 的孔心磁化删尾量，上盖 $C/\log D$，截全时为零。若 $w_Z(\sigma_Z)$ 大于固定小门槛，(2) 增大 $C$ 后直接成立；小时用双面退步 (1) 和有限格穿根 (3)。$w_Z(\sigma_Z)$ 可用 $w_Z(1-\rho+m-1)$ 替换，只差共同倍数。不能直接去掉 $1-\rho$。

## 留数比与删尾同时使用

若 (1) 失败，沿反面列记
$$
        p=\theta_W(0),\qquad e=\theta_Z(\sigma_Z)-p,\qquad
             d=\theta_W(t)-p,\qquad e=o(\min\{1,B,d\}).
$$
这里双面退步 (1) 用于 $d$。有限格穿根 (4) 已给
$$
              p=O(e),\qquad
         m P_{Z,\sigma_Z}\gtrsim P_{W,0}\asymp N.                 \tag{3}
$$
只在排除 $p\gg e$ 的子列时用负向试验，且该子列的原始剂量确可保持非负。其余子列只需**向右**过一次根。因为 $\rho\le1$ 且 $t>0$，若 $\sigma_Z=0$，则 $\rho=1$ 且 $m=1$，小侧全表 $z=w$ 在根上，违反稀疏外表稿中 09 共同窗 (4) 退步至终点的有界性。于是 $\sigma_Z>0$，有 $e>0$，也可由格上首根序及正方向严格性直接判断。

现在不再对新方向作负向微分。取 $u=u_W$，在未加新标的 $s=0$ 处用双面退步 (5)，得到
$$
       J_Z(u/m)
        =J_Z(u_Z/(1+\sigma_Z))
        \ge\frac{P_{Z,\sigma_Z}}{p+e}-O(P_{Z,\sigma_Z})
        \gtrsim N/e .                                               \tag{4}
$$
小侧去核表的磁荷非负。另一方面
$$
         J_W(u/(1+t))\le K+C N\left(1+\frac1d\right).             \tag{5}
$$
$d$ 小时直接代极点式；若有固定正下盖，用新方向稿的 $P$ 在固定短实段的正导数及与一的间隔，见有限格穿根 (5) 后的论证。不能将未退的大侧整窗磁荷用于 (5)，它可以无穷。

用稀疏外表 (2) 于 $u=h_W+k_W$。$h_W$ 的支撑在半宽二的盒内，$F_W(k_W)<1$。故
$$
                   J_Z(u/m)\lesssim 1+K+J_W(u/(1+t))
                                \lesssim 1+K+N+N/d .
$$
因 $N\ge1$，$e\ll1$、$e\ll d$ 及 $e\ll N/K$，该式与 (4) 矛盾。证得 (1)。

## 原单位的一项必要条件

尤其取全表，原两根均在新标剂量零。记 $N_*=h_o^W(f_W-h_W)$，$K_*=J_W(f_W-h_W)$。则
$$
       \min\{1,N_*/K_*,w_W(t)\}\lesssim
                         w_Z\big(1-\rho+M(1+t)-1\big).             \tag{6}
$$
即使 $M(1+t)=1$ 于固定小区间，内荷下降和去核的孔心磁化下降仍可能很大，$N_*/K_*$ 也可能趋零。因此 (6) 不能在只知 $\rho\to1$ 时直接给出矛盾。
