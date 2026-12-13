# 给定整数标记数时，远区原次数集中到法向均值的双向条件

Lacia，ising-max-04（t180）。与 09 合攻的候选。用本批[任意点的检测 (1)–(3)](detect.md)、09 [整数截面 (2)](../../20261211-ising-c4-09/projection/integer.md)（4c9eb4af）、[总次数 (1)–(6)](../../20261211-ising-c4-09/projection/calendar.md)（c745d116），本端[正底表二元表示](pencil.md#固定虚角上的二元表示)（227ae59a）、[局部权 (3)](harnack.md)（6fa2cc58）及[任意下表可加量 (1)](transfer.md)（629fcd23）。这里首先做一个场，最后才换场。

## 条件概率

采用 09 总次数稿的全部条件，$F(f)=1$，$b\le f/4$ 是所选中央方向，$\alpha=D F(f)$，$d=\alpha(b)$。按 $-\log M(f)$ 的正系数中访问外表的项，每槽按所在位置的 $b/f$ 独立作一次标记；以下条件于标记总数 $N_b=n$。$n\to\infty$ 可与表列任意联动，$L(g)$ 计全部槽的权重和，不只计标记。取逐行 $0\le g\le1$，要求其支撑与 $b$ 有固定正距。记
$$
   p=\alpha(gf),\qquad a=\frac d n g f,\qquad
   w=f-b,\quad w_x=f-x b,\quad x=x_n\to0,\quad nx\to\infty .
$$
可取 $x=n^{-1/2}$。则
$$
 \boxed{\begin{aligned}
   &d L(g)/n-p\longrightarrow0\quad\text{依条件概率}\\
  \Longleftrightarrow\quad
   &n R_{f-a}(b)=p+o(1)\\
  \Longleftrightarrow\quad
   &\exists\ 0\le a'\le a,\quad
        \alpha(a-a')=o(d/n),\qquad R_{w_x}(a')^{-1}\to0 .
 \end{aligned}}                                                     \tag{1}
$$
可取 $a'=a|_G$，可测即可，零方向倒长度读零。第三行只在一张下表上检验。

在两场真格条件下，若 $b$ 为共同原格标，$g$ 格常值，则第一行在一侧成立当且仅当在另一侧成立。尤其补上了 09 总次数稿末节单靠可加量常数比较尚缺的反向。$p,d$ 可以逐行改变。沿 $p\to0$ 的子列，三行用 09 总次数及 $a'=0$ 即得；以下取 $p$ 有正下盖。

## 两块算子上的同一实参数

第一、二行等价由 09 总次数 (1)、(2)、(6)，在 $z=1$ 取值，若 $p$ 不收敛则沿每个收敛子列读。第二、三行的证明中，在 $w$ 处取 $b,a$ 两块表示，**第二块已乘 $d/n$**，
$$
       T=\begin{pmatrix}B&Q^*\\ Q&H\end{pmatrix},
      \quad B e=e,\quad \|e\|=1,\quad q=Qe,\quad
                   \|q\|^2=p/n .
$$
$B_\perp=B|_{e^\perp}$ 的谱在 $[-1/4,1-\delta]$，$\delta>0$ 固定，$Q_\perp=Q|_{e^\perp}$，$H\succeq-F(a)I\succeq-I/n$。用有限逼近时先逐行取限，首根用本行调单位令其恰为一。所需公式及估计在有限层的误差可任意小，与 09 总次数 (3)–(4) 同一传递。定义
$$
  H_* =H+Q_\perp(I-B_\perp)^{-1}Q_\perp^*,\qquad
  H(x)=H+(1-x)Q[I-(1-x)B]^{-1}Q^* .
$$
$H(x)$ 是在 $w_x$ 上沿 $a$ 的有号倒根矩阵。消去第一块时多出的 $b$ 方向剂量为 $1-x$。由上述谱隙，
$$
  \boxed{\begin{aligned}
       (1-Cx)(H_*+I/n)&\preceq H(x)+I/n
                                \preceq H_*+I/n+x^{-1}qq^*,\\
       n R_{f-a}(b)&=[1+O(1/n)]\, n\langle q,(I+H_*)^{-1}q\rangle .
   \end{aligned}}                                                   \tag{2}
$$
第一行对 $B_\perp$ 的各本征值用 $(1-x)(1-\lambda)/(1-(1-x)\lambda)$ 介于 $1-Cx$ 与一。次行即 09 总次数 (4) 后的消元，$R_{f-a}(b)\le p/n$。这里没有将 $H$ 取为有界算子的一致极限。

若第三行成立，在 $a'$ 上重做 (2)，$p'=n\alpha(a')/d=p+o(1)$。$H(x)$ 顶趋零，第一行给 $H_*$ 范数也趋零，故 $n R_{f-a'}(b)=p+o(1)$。用 $a'\le a$ 和支撑平面上盖 $n R_{f-a}(b)\le p$ 即得第二行。这个充分方向甚至不需支撑分离。

## 必要性用总导数损失

现在设第二行成立。两块表示给
$$
 \begin{aligned}
      \Gamma_{ba}(w_x)
         &=\|Q[I-(1-x)B]^{-1}\|_{\rm HS}^2
                                  =\frac{p}{nx^2}+O_\Delta(p/n),\\
      q_b(w_x)-q_b(w_x-a)
         &=\operatorname{Tr}\!
             \left((I+H(x))^{-1}Q[I-(1-x)B]^{-2}Q^*\right)\\
         &\ge x^{-2}\langle q,(I+H(x))^{-1}q\rangle .
 \end{aligned}                                                      \tag{3}
$$
首行余项由 09 整数截面 (2) 证明中的 $\Gamma_{ba}(w)\lesssim_\Delta p/n$ 和 $B_\perp$ 谱隙，$\Delta$ 是支撑距离下盖。次行对 $\log\det(I+H(x))$ 在已加剂量 $1-x$ 上微分，$q_b$ 是点磁化沿 $b$ 积分。第一枚对应的秩一项单独给末行。由 (2) 和 $1/(nx)=o(1)$，
$$
     \langle q,(I+H(x))^{-1}q\rangle
        \ge\frac{\langle q,(I+H_*)^{-1}q\rangle}
                    {1+x^{-1}\langle q,(I+H_*)^{-1}q\rangle}
        \ge (p-o(1))/n .
$$
(3) 的次行等于 $\int_0^1\Gamma_{ba}(w_x-t a)dt$，被积函数非增且非负。故
$$
              \Gamma_{ba}(w_x-a/2)
                              =(1-o(1))\Gamma_{ba}(w_x).          \tag{4}
$$
取一枚 $o$ 在 $b$ 的支撑内，使 $\Gamma_{oa}$ 的同一比也趋一，按分母加权平均即可。由同一外标的 Harnack 比较，$i$ 在 $a$ 的支撑上时，$\Gamma_{oi}(w_x)/\Gamma_{bi}(w_x)$ 的位置变化只有固定倍。确实比较任两枚 $b$ 位置和共同外标 $i$，$b$ 的直径有上盖，距离有固定下盖，所得局部权的比不再读 $i$。积分另一枚位置得结论。

按 (4) 的点标版本和 Markov，可在 $a$ 上取 $a'=a|_G$，使整个 $G$ 上
$$
       \Gamma_{oi}(w_x-a/2)/\Gamma_{oi}(w_x)=1-o(1),\qquad
              \Gamma_{b,a-a'}(w_x)=o(p/(nx^2)).
$$
沿 $a-a'$ 用 (3) 首行的首项下盖即得 $\alpha(a-a')=o(d/n)$。在 $w_x$ 把 $a/2$ 换成更小的 $a'/2$，上面相对误差只减。用任意点的检测 (2)，$F(a'/2)\le1/n$，故 $R_{w_x}(a')^{-1}\to0$。这证明第三行。

## 换场

$w_{x,Z}=w_{x,W}/\rho$，两者是共同真格极值表的下表。小侧的保留 $a'$ 在大侧取 $\rho a'$，反向同理。即使 $G$ 切开了某些格，遗漏的法向质量仍同阶，由 04 [原格点标比较 (3)](harnack.md)和[全部局部权 (1)](equal.md)（29089b80）或 09 [原格有源格比较 (1)](../../20261211-ising-c4-09/projection/grid.md)（ce6d9a5b）。按任意下表可加量 (1) 转第三行的末项。由此完成反向，未将两场的所有带权谱逐一对齐。
