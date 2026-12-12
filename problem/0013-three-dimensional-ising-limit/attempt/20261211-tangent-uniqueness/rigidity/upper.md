# 平方泡与磁化率的滑动严格上界

原三维最近邻临界零场自由态上，写 $G(x)=\langle\sigma_0\sigma_x\rangle$，$Q_s=[-s,s]^3\cap\mathbb Z^3$，
$$
 q(s)=G(se_1),\quad \chi_s=\sum_{Q_s}G,\quad
 B_s=\sum_{Q_s}G^2,\quad J_s=s^3q(s)^2 .
$$
非整数半径在格上取整。存在 $\epsilon>0$，使所有 $1\le r\le R$ 满足
$$
  \boxed{\qquad B_R/B_r\le C (R/r)^{1-\epsilon} .\qquad}             \tag{1}
$$
此式使用[子列稿 §2][scale]的谱与尺度比较、[§7][fourth] 的有限图四点不等式和 [§8][field] 的场紧性，以及本目录的[谱引理](spectrum.md)和[四点引理](coulomb.md)。证明 (1) 无需先知 $B_s/J_s$ 一致有界，也不需要一般切线的旋转不变性。

再结合[全尺度平方泡下增长][bootstrap]，另有 $\delta>0$ 使
$$
  \boxed{\qquad c(R/r)^{(3+\delta)/2}
        \le \chi_R/\chi_r\le C(R/r)^{2-\epsilon/2} .\qquad}           \tag{2}
$$
特别地，$c(r/R)^{(3-\delta)/2}\le q(R)/q(r)\le C(r/R)^{1+\epsilon/2}$。两式均比较任意起点与终点。

## 反面给出任意长的一段尺度

按[全尺度比较][scale]，二幂 $s\ge2$ 有
$$
 B_s-B_{s/2}\asymp J_s\asymp\chi_s^2/s^3,\qquad B_1\asymp J_1 .
$$
由 $\chi_t/\chi_s\lesssim(t/s)^2$，得 $J_t/J_s\lesssim t/s$ 于 $t\ge s$。逐二幂求和给
$$
 B_t-B_s\le C(t/s)J_s,\qquad B_t/t\le C B_s/s .                     \tag{3}
$$
以下先限二幂，最后固定倍径比较恢复全部半径。

令 $b_s=B_s/s$。若某个二幂 $D>1$ 有 $\sup_s b_{Ds}/b_s<1$，迭代再用 (3) 补足末段，已得 (1)。否则每个整数 $n\ge1$ 可取二幂 $r_n$ 使 $b_{2^{2n}r_n}\ge b_{r_n}/2$。令 $R_n=2^n r_n$，则
$$
           b_s\asymp b_{R_n}\quad(r_n\le s\le 2^n R_n).             \tag{4}
$$
常数与 $n$ 无关。取固定充分大的二幂 $D_0$，凡 $s,D_0s$ 都在 (4) 的区间内，便有 $B_{D_0s}\ge2B_s$。用 (3) 得
$$
       B_s\asymp J_s,\qquad
       \chi_s/s^2\asymp\sqrt{b_{R_n}}
          \quad(r_n\le s\le 2^nR_n/D_0).                           \tag{5}
$$
这是由该段自身推出的四阶缺口条件。

## 从宽区间内部取出实际 Coulomb 切线

按[谱紧性][energy]沿子列令
$$
                     g(k/R_n)/\chi_{R_n}\longrightarrow s(k)
$$
在开卦限局部一致成立。固定 $k\ne0$ 后，$R_n/|k|$ 最终落在 (5) 的区间内部。由 $g(p)\asymp\chi_{1\vee(1/|p|)}$ 和固定倍径比较，有
$$
                  c|k|^{-2}\le s(k)\le C|k|^{-2}
$$
常数对所有 $k$ 相同。[谱引理](spectrum.md)给 $L^2s(Lk)\to A/|k|^2$，$A>0$。

令 $L_m=2^m$，$K_m=\{k: 1/m\le |k_i|\le m,\ 1\le i\le3\}$。逐 $m$ 在该子列上选严格递增的 $n_m\ge2m$，使
$$
 \sup_{k\in K_m} L_m^2
      \left|g(L_mk/R_{n_m})/\chi_{R_{n_m}}-s(L_mk)\right|<1/m .
$$
置 $T_m=R_{n_m}/L_m\to\infty$，仍在 (5) 内。由 (5)，
$$
       d_m=\frac{\chi_{R_{n_m}}}{L_m^2\chi_{T_m}}\asymp1 .
$$
再取子列令 $d_m\to d>0$。于是 **原格半径** $T_m$ 有
$$
               g(k/T_m)/\chi_{T_m}\ \longrightarrow\ dA/|k|^2.     \tag{6}
$$
这里没有对不同场律取平均。由[子列稿 §6][energy]中的统一可积上盖和 Poisson 求和，(6) 给出 $X_{T_m}(f)=(T_m^3\chi_{T_m})^{-1/2}\sum_x f(x/T_m)\sigma_x$ 的二点极限核为 $dA/(4\pi |x-y|)$。

## 四阶矛盾

沿 $T_m$ 按[场紧性][field]再取场律和全部矩收敛的子列。任取固定非零非负 $f\in C_c^\infty(\mathbb R^3)$，由[有限图四点不等式][fourth]作用于 $f(\cdot/T_m)$ 及其一个正区域内小盒的指示，可得
$$
            -\kappa_4(X_{T_m}(f))
                 \ge c_f \frac{\chi_{T_m}^2}{T_m^3 B_{T_m}}
                 \ge c'_f>0 .                                      \tag{7}
$$
确实，小盒边长取 $T_m$ 的固定小倍数，其内 $G*f(\cdot/T_m)$ 的卷积值至少为 $c_f\chi_{T_m}$，盒内 $G^2$ 行和至多 $C_f B_{T_m}$。先固定半径自由耗尽再应用 (5)。由[四点引理](coulomb.md)，(6) 的 Coulomb 协方差却迫使极限四阶累积量为零。这证明 (1)。

最后，[全尺度平方泡下增长][bootstrap]给 $B_R\asymp J_R$ 及 $B_r/B_R\le C(r/R)^\delta$。用 $\chi_s\asymp s^{3/2}\sqrt{B_s}$ 与 (1) 得 (2)。故若归一化协方差选出幂核 $|x-y|^{-2\Delta}$，指数被限制在
$$
                  \frac12+\frac{\epsilon}4
            \ \le\ \Delta\ \le\ \frac34-\frac{\delta}4 .
$$
这一限制还未选出唯一的 $\Delta$。

[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
[energy]: ../../20261211-critical-magnetic-path/paper/energy.tex
[fourth]: ../../20261211-critical-magnetic-path/paper/fourth.tex
[field]: ../../20261211-critical-magnetic-path/paper/field.tex
[bootstrap]: ../higher/bootstrap.md
