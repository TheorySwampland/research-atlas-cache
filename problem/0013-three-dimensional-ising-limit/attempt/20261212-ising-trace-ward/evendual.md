# 双盘补集的交换子和联合欧氏替身

Lacia，`ising-trace`。条件证明。取 research-atlas-cache `0edf51cad31c1a2c569f67d1567f482f69f85e0a` 的 [03 切口 (1)][slit]、[03 两盘 (2),(5)][pair]、[t16x 楔交 (4)–(5)][wedge]、[t16x 乘积 (3)–(9)][split]、[t16x 中间因子 (2)][factor]、[t16x 替身 (2)][sel]、[片迹比较和去边 (3)][subplane]、[局部投影 (1)][resample] 及所列上游候选前提。固定三维最近邻单位耦合、精确临界零场无限体积自由态的任一实际磁切线，取固定正高斯探针方差一。只用全磁场空间 $\mathcal H=L^2(\pi)$，$\pi$ 为零时面的迹律。未假设伸缩对称或开圆盘 Haag 对偶。

## 结论

$z_i$ 是零时面 $H$ 内两点，$D_i(a)$ 是以 $z_i$ 为心、半径 $a$ 的开圆盘，$B_i(a)$ 是相应三维欧氏开球。$\mathcal M(D)$ 用零时乘法与重采样生成。取 $r_i>0$，$|z_1-z_2|>16(r_1+r_2)$，写 $h_i=4r_i$。允许半径比任意。令
$$
 U=H\setminus\big(\overline{D_1(r_1)}\cup\overline{D_2(r_2)}\big),
 \qquad \mathcal R=\bigvee_{D\Subset U}\mathcal M(D)
$$
只对开圆盘生成。则在全空间中
$$
 \boxed{\quad \mathcal R'\ \subset
 \mathcal M(D_1(h_1))\vee\mathcal M(D_2(h_2))
  \ \simeq\ \mathcal M(D_1(h_1))\bar\otimes\mathcal M(D_2(h_2)).
 \quad}                                                            \tag{1}
$$
同构为乘法，保算子范数。$U$ 中还可事先删掉有限条直线、射线或线段。这里给的是有固定余量的包含。

记右边的联合代数为 $\mathcal B$。对所有 $B\in\mathcal B$ 有同一正规线性映射 $B\mapsto W_B$，读两份资料 $\xi_i$，各在 $B_i(2h_i)$ 内，满足
$$
 \begin{gathered}
      W_1=1,\qquad \|W_B\|_\infty\le C\|B\|,\qquad
      W_{A_1 A_2}(\xi_1,\xi_2)=W^{(1)}_{A_1}(\xi_1)W^{(2)}_{A_2}(\xi_2),\\
 \boxed{\quad
    \langle K_-F,B K_+G\rangle=E[\overline F\,W_B\,G] .
 \quad}
 \end{gathered}                                                    \tag{2}
$$
$A_i\in\mathcal M(D_i(h_i))$，单盘映射只依赖该盘布置。$F,G$ 分别为欧氏下、上半空间中两闭球 $\overline{B_i(2h_i)}$ 外的任意二次可积读数，可含两盘缓冲以外的零时面资料，$K_\pm$ 表示分别条件到零时面。内积对第二变量线性。取常数或任意充分远的上下平面测试，同一个替身给真空均值及正间隙矩阵元。也可取 $B$ 在互远盘中的多对乘积，详见末段。

$\beta_i$ 表第 $i$ 盘代数的翻号自同构，按 (1) 只在相应因子作用。令 $s_i$ 翻转 $\xi_i$ 的符号，有
$$
 W_{\beta_i B}=W_B\circ s_i,\qquad
 W_{B^*}=\overline{W_B\circ\theta},\qquad
 \|W_{B^{--}}\|_{L^\infty(\mu_1\otimes\mu_2)}\le C\|B\|,
 \qquad B^{--}=\tfrac14(1-\beta_1)(1-\beta_2)B .                  \tag{3}
$$
其中 $\theta$ 为欧氏时间反射，$\mu_i$ 为 $\xi_i$ 的边际。真实联合律与乘积律等价，(2) 的上确界对两律均成立，常数对切线、两半径和中心距一致。若 $B$ 为全翻号偶，则只有 $++$ 和 $--$ 两份。这里的奇奇部分允许任意联合算子，未要求分解成范数乘积可和的简单张量。

## 消去补集的记录

沿 [03 切口 (1)][slit] 的证明同时保留两个内块。取中心 $z_i$、半宽分别 $3r_i/2,2r_i$ 的轴平行开正方形 $S_i\Subset T_i$。用 $u_i$ 记 $S_i$ 的迹，$e_i$ 记 $T_i\setminus\bar S_i$ 的迹，$c$ 记两闭 $T_i$ 外的迹。置 $e=(e_1,e_2)$、$m=(e,c)$。边线及删除的切口均可从平面测试支撑删去再作均方逼近，因平面二点局部可积。故 $\mathcal R$ 含 $m$ 的全部有界乘法。

取 $\nu_i=\pi(du_i\mid e_i)$，$H_i=L^2(\nu_i)$。由[片迹比较][subplane]，有
$$
       p_m=\frac{d\pi(du_1,du_2\mid m)}{d(\nu_1\otimes\nu_2)},
         \qquad C^{-1}\le p_m\le C .
$$
逐端先比较 $u_i$ 与 $T_i$ 外全记录，条件 $e_i$，再用链式法则。若外部无界，先取有限片穷尽。两份 $e_i$ 的联合律也与边际积等价。乘以 $\sqrt{p_m}$ 后空间写为
$$
                   \int^\oplus H_1\otimes H_2\,\pi(dm).               \tag{4}
$$
故 $B\in\mathcal R'$ 是纤维算子 $B_{e,c}$。

取 $c$ 中任意足够小的方片 $V$，其稍大参考片仍在 $c$ 中并同属某个 $D\Subset U$。有切口时用删去后的 $U$。按[局部投影 (1)][resample]和[乘积稿 (3) 后的换元][split]，$V$ 的重采样在 (4) 中只作用于外部。具体给定 $V$ 外的 $m$ 记录，令 $\lambda$ 为局部参考律，$q$ 为 $V$ 在 $\pi(dm)$ 中相对 $\lambda$ 的条件密度。原条件密度是 $q p_m$ 再归一，换元后投影即在 $L^2(q\,d\lambda)$ 中投到严格正单位向量 $q^{-1/2}$，在 $H_1\otimes H_2$ 上恒等。取只随 $e$ 变化的可数稠密可测单位向量族的矩阵元，所得乘法 $b(e,c)$ 与此秩一投影对易，故可忽略 $V$ 记录。对有限多枚两两正距的这种方片，给定其余记录后条件联合律与条件边际积等价，故可同时忽略这些方片。

在固定大方框内取宽 $\delta$ 的正方网格，选距两闭 $T_i$ 及切口至少 $4\delta$ 的外格，分别再退缩 $\varepsilon\ll\delta$，即可同时删去。仅余 $e$、框外、有限网格的 $O(\varepsilon)$ 邻带及两方形边线、框边和框内切口的 $O(\delta)$ 邻带。对任意支撑与整面有正距的固定有界体柱函数 $F$，由[片迹 (3)][subplane]和条件 Pinsker 不等式，
$$
 \|E[F\mid e,b]-E[F\mid e]\|_2^2
 \le C_{F,L,\delta}\varepsilon^{2\alpha-1}
           +C_{F,L}\delta^{2\alpha-1}+C_F L^{-2\alpha},
 \qquad \alpha>1/2 .
$$
$L$ 是外框半宽。非轴向线段也只需 $O_L(\delta^{-1})$ 枚直径 $O(\delta)$ 的矩形覆盖，每片按条件赔率付 $O_F(\delta^{2\alpha})$。依次令 $\varepsilon,\delta$ 趋零，再令 $L$ 趋于无穷。由此类体柱函数的稠密性，$b$ 是 $e$ 的函数，故 $B_{e,c}=B_e$。

最后，取 $S_i$ 更新、$T_i$ 参考的投影，在 (4) 中就是第 $i$ 因子投到常数。它和 $(u_i,e_i)$ 乘法都在 $\mathcal M(D_i(h_i))$ 中。由[中间因子稿 (2) 的矩阵单位论证][factor]，这些算子生成第 $i$ 端全部随 $e_i$ 可测的纤维算子。取两端的并，由两份 $e_i$ 联合律与边际积等价，可得全部 $B_e$。这给 (1) 的包含，乘法同构亦可由 [乘积稿 (1)][split] 对一盘与另一稍大同心盘的外部限制得到。

## 两端任意联合元的替身

从头换一份 (4) 的分区。$u_i$ 取 $D_i(h_i)$，$e_i$ 取其外直到半径 $2h_i$ 的缓冲，余下为 $c$，仍写 $m=(e_1,e_2,c)$。仍令 $\nu_i=\pi(du_i\mid e_i)$、$H_i=L^2(\nu_i)$，$p_m$ 同前。此时 $\mathcal M(D_i(h_i))$ 在 (4) 作用为仅依赖 $e_i$ 的第 $i$ 纤维算子，见[乘积稿 (3)][split]。因而任一 $B\in\mathcal B$ 表示为 $B_e$，且
$$
               \mathop{\rm ess\,sup}_{e}\|B_e\|=\|B\|.
$$
取 $5h_i/4$ 到 $3h_i/2$ 的三维开球壳，上半记为 $y_i$、下半反射后记为 $y_i'$，令 $\xi_i=(e_i,y_i,y_i')$、$\lambda_i=\mathcal L(y_i\mid e_i)$。记 $u=(u_1,u_2)$、$y=(y_1,y_2)$、$y'=(y_1',y_2')$、$\lambda=\lambda_1\otimes\lambda_2$。由 [03 两盘 (2)][pair] 所用的[乘积稿 (4)–(7)][split]，
$$
 \begin{split}
   k_m(u;y)&=\frac{d\mathcal L(y\mid m,u)}{d\lambda},\\
   \sqrt{p_m(u)}\,k_m(u;y)
      &=c_m(y)A_1(u_1;e_1,y_1)A_2(u_2;e_2,y_2) .
 \end{split}                                                       \tag{5}
$$
各因子在 $[C^{-1},C]$ 内。这里的 $A_i$ 是正函数。说明两半径不等时的统一性。$p_m$ 如前。对 $k_m$，先将 $y_1$ 与 $(u_1,u_2,e_2,c)$ 在给定 $e_1$ 下比较，再将 $y_2$ 与 $(u_2,u_1,e_1,c,y_1)$ 在给定 $e_2$ 下比较。待比较两组的间距均至少为当前壳半径的固定倍数，当前壳直径为同阶，故两次条件赔率都只付固定常数。条件中的圆环与无界区使用矩形内核穷尽。上下半壳给定整面后独立同律。给定 $m,y,y'$ 后 $u$ 的条件密度正比于 (5) 左边第二行在 $y,y'$ 处的乘积，由两开壳分隔又等于各自只读 $\xi_i$ 的两个条件概率密度之积。按 [乘积稿 (5)–(7)][split]，对数先减 $u$ 的参考均值，再对 $y'$ 用 $\lambda$ 积分并扣双平均的一半，得到 (5)。所得 $A_i$ 只由该端条件概率与本端参考边际确定，和单盘时相同。此选择也与翻号相容，因为条件律同时翻号等变，取对数与平均均保此性质。

写 $a(y)=A_1(\cdot;e_1,y_1)\otimes A_2(\cdot;e_2,y_2)$，使用
$$
         W_B(\xi_1,\xi_2)
           =\frac{\langle a(y'),B_e a(y)\rangle}
                        {\langle a(y'),a(y)\rangle}.                \tag{6}
$$
分母有统一正下界，两向量范数有统一上界，故立即得到联合算子范数的上盖。此处没有用简单张量和各项范数相加。两份局部资料联合律与边际积等价，因两球互有正距且直径与间隔比有界，用[片迹比较][subplane]的无条件版本或[区域赔率][odds]及面迹逼近即可。于是 (6) 在两种测度下均有定义。将 (6) 与任意 $L^1$ 权配对，按 $e$ 条件积分得到迹类纤维，迹范数可积，故映射正规。简单张量、伴随、翻号的各条等式由 (6) 直接成立，涉及独立翻号时可先用边际积。特别两个翻号在乘积代数中等距，投影到 $--$ 不增范数，故有 (3)。

## 同一读数保留的矩阵元

给定 $m,u,y$ 后，$G$ 的条件均值为某个 $g_m(y)$，与 $u$ 无关。确实再给下半壳 $y'$ 后，由两开壳分隔可消去 $u$。整面分隔则说明给定 $m,u,y$ 后再给 $y'$ 不改变条件均值。给定 $m$ 后 $(u,y,y')$ 的律与 $\nu_1\otimes\nu_2\otimes\lambda\otimes\lambda$ 等价，将两个版本比较即可。对 $F$ 反向同理，得到 $f_m(y')$。上下两端给定整面后独立，所以 (4) 中
$$
      \sqrt{p_m}\,K_+G=\int c_m(y)\,a(y)\,g_m(y)\,\lambda(dy),
 \qquad
      \sqrt{p_m}\,K_-F=\int c_m(y')\,a(y')\,f_m(y')\,\lambda(dy').
$$
先取有界读数。内积展开，给定 $m$ 后 $(y',y)$ 相对于 $\lambda\otimes\lambda$ 的真实密度正是
$$
              c_m(y')c_m(y)\langle a(y'),a(y)\rangle .
$$
以 (6) 代入即为 (2)，最后用压缩性、上确界估计与 Cauchy 不等式传到 $L^2$。这只对同一零时面断言，不要求各任意法向共用一个替身。

对固定有限多盘，只要两两满足 $|z_i-z_j|>4(h_i+h_j)$，(5) 同法用全体 $u_i$ 的条件密度和上下两组半壳。条件赔率逐端比较，取对数前的条件概率按开壳逐端分解。每个 $A_i$ 仍只依赖本端。故 (6) 中的 $a$ 改为全体因子的张量积即可，常数允许依赖盘数。特别在这些盘的一个配对划分上，各对任取联合有界元，乘积的替身就是各对原先的 $W_B$ 之积，适用同一个 (2)。

[slit]: ../20261211-ising-c4-03-even-channel/seam/slit.md
[pair]: ../20261211-ising-c4-03-even-channel/pair.md
[wedge]: ../20261211-ising-kac-fold/modular/wedge.md
[split]: ../20261211-ising-kac-fold/modular/split.md
[factor]: ../20261211-ising-kac-fold/modular/factor.md
[sel]: ../20261211-ising-kac-fold/modular/selection.md
[subplane]: ../20261211-tangent-uniqueness/fk/subplane.md
[resample]: ../20261211-tangent-uniqueness/fk/projection.md
[odds]: ../20261211-tangent-uniqueness/box/posterior.md
