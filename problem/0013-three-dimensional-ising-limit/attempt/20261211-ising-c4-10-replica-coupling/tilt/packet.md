# 大空球中两份正源的条件合并损失

ising-c4-10 内部 tilt。沿用[相对奇偶投影 (1)](cavity.md)、t13w [两团稿](../../20261211-scale-rigidity/capacity/loss.md)、t13t [任意外记录的平移 (1)–(2)](../../20261211-conformal-locality/local/translation.md)及所引候选输入。本文 $A,B,C$ 表三份非负源，并非两层测试的伸缩、振幅响应。

## 结论

两个中心 $x,y$ 在同一张平面，相距 $r>0$。$A,B$ 分别支在半径 $\delta r$ 的两个中心面盘内，$C$ 在平面上且避开 $x$ 周围半径 $Lr$ 的开球。三个源均为有界紧支非负面密度。$\delta$ 充分小、$L$ 充分大，均取固定模型常数。置
$$
       m=m_C(x),\qquad s=s_C(x),\qquad g=g(r).
$$
定义
$$
      D(A,B\mid C)=q(C+A)+q(C+B)-q(C+A+B)-q(C) .
$$
则
$$
 \boxed{\quad
   D(A,B\mid C)\asymp
        s\,q(A)q(B)\big[m+K(r)(q(A)+q(B))\big].
       \quad}                                                       \tag{1}
$$
对法向 $n$，以 $A_u,B_v$ 表全部平移到高度 $u,v$ 的两份面密度。则
$$
 \begin{aligned}
   r^2\big|\partial_u\partial_v|_0\,q(C+A_u+B_v)\big|
                                      &\le C_0 D(A,B\mid C),\\
   r^2\big|\partial_u\partial_v|_0\,\log M(A_u+B_v)\big|
                                      &\le C_0 K(r)q(A)q(B).
 \end{aligned}                                                       \tag{2}
$$
常数不依赖源形状、强度及切线单位。此页的空间导数只移动两小包，不移动外部源。下一稿要把任意其余内场加回去。

## 给两份权留下小壳

记 $a=g q(A), b=g q(B), \mu=m/g$。两包各自归一指数权 $W_A,W_B$ 由零场开壳预测代换，仍记
$$
               W_A=1+U_A+V_A,\qquad W_B=1+U_B+V_B,
$$
$U$ 翻号奇，$V$ 翻号偶且零场均值为零。可用各自中心半径 $r/100$ 以内的壳，且对某 $\gamma>0$，
$$
 \begin{aligned}
  \|U_A\|_\infty&\le C a,\qquad
  \|V_A\|_\infty\le C\delta^\gamma a^2,\qquad
                   \mathcal L_X(U_A)=q(A),\\
             E[U_A U_B]&\asymp a b .
 \end{aligned}                                                       \tag{3}
$$
$B$ 的单份估计同理。这里 $a,b\le C$，甚至 $\le C\delta^{\alpha}$，$\alpha>1/2$ 是滑动幂下端。

说明传递。原格先在半径为固定充分大倍的 $\delta r$ 壳上使用 t13w [归一指数权 (3)](../../20261211-scale-rigidity/capacity/loss.md#一枚外盒先读掉原格正源)。再推到固定小倍 $r$ 的壳，由有号奇投影和偶混合，奇部上确界至多 $C a$，中心化偶部上确界至多
$$
              C P(\delta r,r)\,g(\delta r)^2 q(A)^2
                   \le C\delta^\gamma a^2 ,
$$
尺度在原格先用真实格长，见所引稿的[远隔合并](../../20261211-scale-rigidity/capacity/loss.md#远隔合并)。同一段的两份奇投影首项给 $E U_A U_B=K(r)q(A)q(B)(1+O(\delta^\gamma))$，只须固定 $\delta$ 充分小。正源的格权用真实格胞单位乘面窗的胞积分。传递到切线时，每份奇偶配对都可以在原来两份指数权上计算，故固定源指数矩的收敛足够。第一次的固定倍壳和第二次的壳之间留出充分大的比例。上确界界可先对壳外的任意非负有界柱测试传递，再用密度。连续场中以零场的开壳条件均值作代表，采用 t13s [开壳分隔](../../20261211-tangent-uniqueness/box/markov.md)；可在开壳稍内侧应用已证的上确界。开壳替换不改对所有外部资料的配对，也不改磁荷。两份代表及平移过的版本均按此使用。

## 分子、分母的估计

暂设 $s>0$。写 $l(F)=g\ell_C(F)/s$，并定义
$$
 \begin{aligned}
   \alpha_A &= E_C(W_A-1),\qquad u_A=l(W_A),\\
   V&=(W_A-1)(W_B-1),\qquad
   \beta=E_C V,\qquad w=l(V).
 \end{aligned}
$$
单份指标 $B$ 同理。由 (3) 及[相对投影 (1)](cavity.md)得
$$
 \begin{aligned}
 u_A&=a(1+O(L^{-\gamma})),\\
 c\mu a\le\alpha_A&\le C\mu a+C\delta^\gamma a^2,\\
 c a b\le\beta&\le C a b ,\\
 |w|&\le C a b\,[L^{-\gamma}\mu+\delta^\gamma(a+b)] .                \tag{4}
 \end{aligned}
$$
第一行对 $W_A-1$ 用一次范数 $O(a)$。第二行的奇部等于 $\mu a(1+O(L^{-\gamma}))$。偶部 $E_C V_A\ge0$，因为可退回 $\cosh X(A)/M(A)-1$，用 GKS 展开。第三行中 $E_C U_AU_B$ 用偶混合换回零场，绝对误差至多 $C L^{-\gamma} a b$；其余项至少有一个 $V_A$ 或 $V_B$，上确界中的 $\delta^\gamma$ 足以吸收。末行的关键是在 $U_A U_B$ 和 $V_A V_B$ 上用[双域偶项 (5)](cavity.md#偶响应为何能同时保留两条腿)，产生 $L^{-\gamma}\mu$。另两项用 $|l(F)|\le C\|F\|_1$ 和 (3)。

令 $Z=1+\alpha_A+\alpha_B+\beta=E_C W_AW_B$，则 $1\le Z\le C$。单份的归一后增量为 $s u_A/(g(1+\alpha_A))$。两份一起则为 $s(u_A+u_B+w)/(g Z)$。因此
$$
        \frac{gZ}{s}D(A,B\mid C)
           =\frac{u_A}{1+\alpha_A}(\alpha_B+\beta)
            +\frac{u_B}{1+\alpha_B}(\alpha_A+\beta)-w.             \tag{5}
$$
右侧前两项之和可比于 $a b (\mu+a+b)$，$w$ 由先取 $\delta$ 小、$L$ 大吸收，得 (1)。若 $s=0$，相对投影已给 $\ell_C$ 在两份内包及其小平移上全零，故 (1) 和 (2) 首式也成立。空包情形同样直接。

## 混合法向导数

用 (3) 的各自平移代表。对互离的小包分别使用 t13t [平移公式 (2)](../../20261211-conformal-locality/local/translation.md#一阶公式)。所用两份壳读数 $Z_A,Z_B$ 的支撑分别在半径 $r/10$ 以内，与被平移的局部代表及另一过渡壳分离，范数至多 $C/r$。平移公式对所有内外读数成立，因而可把壳读数与其整体翻号平均，取为偶。对零场配对，混合导数等价于在两份内读数相乘后再乘 $Z_A Z_B$。若只有一边用去常数的读数，另一边取常数，则相应混合项为零。对 $E_C$ 也是如此，外场只是额外的固定外权。对 $\ell_C$ 可先加一枚正距远窗，随后取磁荷极限，用固定局部读数的远端近似及有界壳代表；平移公式在小邻域内使用相同的两份壳代表，且是对有界内读数成立的微积分恒等式，故可先积分再传递。外权有固定指数矩，远端近似在该小邻域对各个固定包一致。

于是
$$
   |\partial_u\partial_v\beta|\le C a b/r^2,\qquad
   |\partial_u\partial_v w|
       \le C a b [L^{-\gamma}\mu+\delta^\gamma(a+b)]/r^2,          \tag{6}
$$
证明同 (4) 的第三、四行，只多了保持奇偶的两份局部乘数。所有仅含单份的 $u_A,\alpha_A$ 等没有混合导数。又在 $u=v=0$，反射 $n\mapsto -n$ 使各个标量的一阶导数均为零。原始 $W_A,W_B$ 有此反射性质，开壳代表可取对称版本，或在配对时退回原始权。

对两份磁荷增量的商 $s(u_A+u_B+w)/(g Z)$ 求混合导数，用 (4)、(6) 和 $|u_A+u_B+w|\le C(a+b)$，得到 $C s a b(\mu+a+b)/(g r^2)$ 的上盖，由 (1) 即得 (2) 首式。对零外源，$\log M(A_u+B_v)$ 的混合项只须把 $\partial_u\partial_v\beta$ 除以 $Z$，同样得到 (2) 末式。
