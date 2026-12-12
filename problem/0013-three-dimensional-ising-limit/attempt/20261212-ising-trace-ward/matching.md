# 交换两份磁流的末端后，两种方向能否保持同一相对偏差

Lacia，`ising-trace`。承接[纵横比 (1)–(8)](log.md)、[伸缩定权 (8)–(9)](weight.md)。这里将原格比较中的真实格面和独立两层**同时**换成不相遇流的两种配对。采用 `03` [带标记的双副本 (1)–(3)][label]的代数，但测的是两枚固定单位方格，并以纵横两个方向的正偏差比作比较。没有假设给定两份连接后的域标仍有 FKG。

## 一张表

取 $y=n e_1$，$i=1,2$，$s,t\in\{-1,1\}$。在第一张方格沿两种对角线各取一根磁对，写
$$
       a_s=(1-s)e_i/2,\qquad b_s=(1+s)e_i/2+e_3,\qquad
       c_t=y+a_t,\qquad d_t=y+b_t .
$$
本页 $c_t$ 表位置。令 $K_{ab}=E\sigma_a\sigma_b$，$K(x)=K_{0x},q_n=K(y)$。在零场有限自由盒取
$$
       L(ac\mid bd)=K_{ac}K_{bd}
                   \Pr^{ac,bd}(a\not\leftrightarrow b)
$$
为两份独立随机电流源分别为 $ac,bd$ 时，两个源分量在并图中不相遇的未归一磁权。对角线和位移下标在 $L$ 内省略。相应的 $L(ad\mid bc)$ 交换第二根磁对的两个端点。

写 $\epsilon_1=-1,\epsilon_2=1$，定义两份带符号的差
$$
       u_i=\epsilon_i\sum_{s,t} st L(ac\mid bd),\qquad
       v_i=-\epsilon_i\sum_{s,t} st L(ad\mid bc).
$$
它们不是逐图非负。先取盒极限。有
$$
 \boxed{\begin{aligned}
     u_i-v_i &= A_i:=\epsilon_i E[F_i^1(0)F_i^1(y)],\\
     u_i+v_i &= B_i+B'_i,\\
     B_i&=2\epsilon_i[K(y)^2-K(y-e_i)K(y+e_i)],\\
     B'_i&=2\epsilon_i[K(y+e_3)^2-K(y+e_3-e_i)K(y+e_3+e_i)] .
 \end{aligned}}                                                     \tag{1}
$$
$F_i^1$ 如[镜深稿](depth.md)。故 $R_1=A_1/A_2,\ R_\infty=B_1/B_2$。

为核实，切换引理给
$$
 \begin{aligned}
    L(ac\mid bd)+L(ad\mid bc)
         &=E\sigma_a\sigma_b\sigma_c\sigma_d-K_{ab}K_{cd},\\
    L(ac\mid bd)-L(ad\mid bc)
         &=K_{ac}K_{bd}-K_{ad}K_{bc}.
 \end{aligned}
$$
第一式可将四源与无源放在一起，保留 $a,b$ 不通的两种配对；第二式因三种双流完全接通的未归一质量相同。各自有自由盒极限。另一核对是用[域标原稿][label]的 $S=(\sigma+\tau)/2,T=(\sigma-\tau)/2$，其中 $\tau$ 独立同律。则 $L(ac\mid bd)=4 E[S_a T_b S_c T_d]$，换端即另一个。给定域标后两色各自铁磁，故未作差的每项均非负。再求 $st$ 加权和，$K_{ab}K_{cd}$ 消去；同层配对和跨层配对分别给 $B_i$ 及 $-B'_i$。这证明 (1)。

## 二阶精度

对所有充分大的 $n$，
$$
    A_i\asymp n^{-6},\qquad B_i\asymp n^{-2}q_n^2,\qquad
             B'_i/B_i=1+O(n^{-2}).                                \tag{2}
$$
前两项由[纵横比 (4)–(7)](log.md)。最后一项需用竖向反射消掉格距一次误差。在 $|x-y|\le 2$ 且 $x_3=0$，设 $k=\log K$。由磁点格差至四阶及反射，
$$
   k(x+e_3)-k(x)=\tfrac12\Delta_3 k(x)=O(n^{-2}),\qquad
   \Delta_i[k(x+e_3)-k(x)]=O(n^{-4}),
$$
$\Delta_i$ 指二阶中心差。将 $B_i$ 写为 $2\epsilon_i K(y)^2(1-e^{\Delta_i k(y)})$，其中最后因子绝对值有 $c n^{-2}$ 下盖。两部分分别比较即得 (2)。

因此 $u_i>v_i>0$ 且 $u_i,v_i\asymp n^{-2}q_n^2$。取
$$
      \omega_i(n)=\log(u_i/v_i),\qquad
                     a_n=n^{-4}q_n^{-2}.
$$
由[滑动幂 (2)][base]，$1/2<\alpha\le\gamma<3/4$，
$$
     c n^{-4+4\alpha}\le a_n\le C n^{-4+4\gamma}.
$$
从而 $n^{-2}=o(a_n)$ 且 $a_n^2=o(n^{-2})$。由 (1) 的和差解出
$$
 \boxed{\begin{aligned}
       \omega_i(n)
        &=2\operatorname{artanh}\frac{A_i}{B_i+B'_i}
          =\frac{A_i}{B_i}\big(1+O(n^{-2})\big)\asymp a_n,\\
       \log\frac{\omega_1(n)}{\omega_2(n)}
        &=\log\frac{R_1(n)}{R_\infty(n)}+O(n^{-2}) .
 \end{aligned}}                                                     \tag{3}
$$
此处宇称来自单位方格。未将一般两条长线的一次位移误差写成二次。

## 单侧目标

在同一份原格表中，以下每一项均足够。
$$
 \begin{aligned}
    &\log\frac{u_1 v_2}{v_1 u_2}\le C n^{-2}
                                    \quad\text{对充分大 }n,          \tag{4}\\
    &\sum_{n\gg1}n^3 q_n^2
                   \left(\log\frac{u_1 v_2}{v_1 u_2}\right)_+
                                                   <\infty .        \tag{5}
 \end{aligned}
$$
(4) 直接蕴含 (5)，因 $\sum n q_n^2<\infty$。(5) 控制 (3) 第二行左端的正部以 $1/n$ 加权的和，因 $\omega_1,\omega_2$ 均与 $a_n$ 可比。由[定权 (9)](weight.md)给 $\mathcal S(M,\infty)<\infty$。加入其选择与速度候选后，(5) 也为完整 C 的必要条件，且弱比较
$$
       \limsup_{n\to\infty} n^4q_n^2
                     \log\frac{u_1 v_2}{v_1 u_2}\le0                \tag{6}
$$
由[纵横比 (8)](log.md)等价于 C。没有从 C 推出 (4)。

将第一个配对和第二个配对分开估，只由 (3) 得两条 $\omega_i$ 各自严格大于 $n^{-2}$ 的量级。相同的二阶余量须在它们**相减以后从一侧**取得。这里没有证 (4)、(5) 或 (6)。

[label]: ../20261211-ising-c4-03-even-channel/orientation.md
[base]: ../20261211-tangent-uniqueness/rigidity/upper.md
