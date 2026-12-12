# 一端只含一条方向时的严格降频

ising-max-03，Lacia。用[天球角区 (1)–(2)](sky.md)、[两端测量 (1)–(2)](channel.md)、[四阶控制 (3)–(5)](thin.md)及各自候选输入。任一实际切线，固定互补角区 $I,J$ 及其单位类空 $a$，$f=(\ell_a)_+$，$I=\{f=0\}$。记 $S=P_{I,1}$，规定 $I$ 内恰有一条角能量方向，不限另一端。对 $K\subset I$ 记 $S[K]$ 为进一步把这条方向限至 $K$ 的投影。$n_\theta=(1,\omega(\theta))$ 是标准未来零向量。下文的降频用原网平移。

## 结论

取任意有界紧局域 $A$，平移记 $\tau_x$。取 Schwartz 函数 $h$，约定
$$
        L=\int_{\mathbb R^{1,2}} h(x)\tau_x(A)\,d^3x,\qquad
        \widehat h(q)=\int h(x)e^{i q\cdot x}\,d^3x .
$$
内积的点号为 Minkowski 约定。$L$ 在每个有界积分区内可用弱积分，余项按算子范数收敛，故属于准局域代数。设 $\widehat h$ 紧支，$K_0\subset I$ 是闭弧，有 $\gamma>0$ 使
$$
           q\cdot n_\theta\le-\gamma\quad
                 (q\in\operatorname{supp}\widehat h,\ \theta\in K_0).
$$
则
$$
     \boxed{\quad S[K_0]\,\mathcal T_I(L^*L)\,S[K_0]=0,\qquad
              \lim_{t\to\infty}\|L U_{-tf} v\|=0
                               \quad(v=S[K_0]v).\quad}             \tag{1}
$$
特别不要求第二端没有能量。只用总动量的前向谱时，第二端可能付出所降的动量。这里消去的是完整的输出范数。

## 两份压缩

若 $K\subset I$ 是非退化闭弧，对所有准局域 $B$ 有
$$
             S[K]\mathcal T_I(B)S[K]
                   =S[K]\mathcal T_K(B)S[K] .                      \tag{2}
$$
先取 $B$ 紧局域且在未来锥内。两边都是对 $E B E$ 的角条件期望。将它们夹在“$I\setminus K$ 内无能量”的谱投影之间，等于先在相应角区代数上再取条件期望后压缩。由[三角选择稿](number.md)两侧计数的压缩步骤，留下交集 $K$。$S[K]$ 在这份投影内，得 (2)。固定时间平移把一般紧局域 $B$ 移入未来锥，$S[K]$ 与物理平移强对易，故用协变性移回。准局域按范数逼近。

若 $B$ 属于一枚开区 $O(K)$ 内的有界紧支局域代数，或由该开区内有限多个内紧菱形生成，则
$$
         \mathcal T_K(B)\in N,\qquad
         \|\mathcal T_K(B)\Omega\|\le\|B\Omega\| .                   \tag{3}
$$
第二式是两端测量稿 (1)。对第一式，取 $f_K=(\ell_{a_K})_+$，其中单位类空 $a_K$ 使 $\{f_K=0\}=K$。所有指定菱形都落在某个 $O_{-t f_K}$，故 $U_{tf_K}E B E U_{-tf_K}\in N$ 对充分大 $t$ 成立。取两端测量稿的单端极限。这里 $O(K)$ 可比未来锥大很多。对紧集上的局域积分，只要每份平移后的支撑紧含于 $O(K)$ 且有共同余量，即可用有限覆盖在该代数中作弱积分。若一枚原支撑菱形不能从所给的表直接读入，只需把该菱形本身作为有限覆盖的一员。

## 窄角区内保留长段

先取任意有界紧局域 $B$，及一维 Schwartz 函数 $\rho$，其 Fourier 支撑为负半轴内的紧集，仍按正相位。设
$$
       B_\theta=\int \rho(v)\tau_{v n_\theta}(B)\,dv,\qquad
       B_{\theta,R}=\int_{|v|\le R} \rho(v)\tau_{v n_\theta}(B)\,dv .
$$
由前向谱，$B_\theta\Omega=0$。截断误差算子范数一致为 $O_m(R^{-m})$，任意 $m$ 都可用。

以 $\mathcal T_I(A)=V^*\pi(A)V$ 记保幺完全正映射的 Stinespring 表示。这里只需 $\pi$ 的范数收缩及 $V$ 的等距性。若不取抽象表示，也可在 $A\otimes v$ 上用内积
$\langle v,\mathcal T_I(A^* B)w\rangle$ 直接完备化。用有限闭弧 $K_i$ 分割 $K_0$，弧长至多 $1/R$，份数至多 $C R$，$\theta_i\in K_i$ 任取。则
$$
         \boxed{\quad
          \sum_i\pi(B_{\theta_i,R}) V S[K_i]v\longrightarrow0
                          \quad(v\in E\mathcal H)
                \quad}                                              \tag{4}
$$
在 $\theta\mapsto B_\theta$ 算子范数连续可微时成立，且可将 $B_{\theta_i,R}$ 换为 $B_{\theta_i}$。

先把 $B$ 作一个共同未来平移，使其定位菱形 $D$ 满足 $\ell_x>2$ 对所有 $x\in\bar D$ 和所有方向。若 $\omega'\in K_i$、$|v'|\le R$，则
$$
       |\ell_{v' n_{\theta_i}}(\omega')|
               \le |v'|/(2R^2)\le1/(2R).
$$
故 $B_{\theta_i,R}^* B_{\theta_i,R}$ 适用 (3)。先取 $v=S Y\Omega$，$Y$ 为 $N'$ 内整模解析有界元。$S[K_i]v$ 是在同一枚 $Y$ 上先作一次角区条件期望，删去 $I\setminus K_i$ 的全部方向，再作 $P_{I,1}$。由四阶控制稿 (5) 及其末句，常数与 $i,R$ 无关。对每一格由 (2)、(3)，
$$
 \begin{aligned}
   \|\pi(B_{\theta_i,R}) V S[K_i] v\|^2
    &=\langle S[K_i]v,\mathcal T_{K_i}(B_{\theta_i,R}^*
                      B_{\theta_i,R})S[K_i]v\rangle\\
    &\le C_Y\|B_{\theta_i,R}^* B_{\theta_i,R}\Omega\|
                     \le C_{Y,B,\rho,m} R^{-m}.
 \end{aligned}                                                       \tag{5}
$$
失去 $O(R)$ 的项数后仍趋零。

为解除向量限制，先换回未截断的 $B_{\theta_i}$，误差按算子范数至多 $C_m R^{1-m}$。在 $K_0$ 上按角度排序，若 $D(\theta)$ 在算子范数可微且导数连续，则
$$
  \boxed{\quad
   \left\|\sum_i\pi(D(\theta_i))V S[K_i]\right\|
       \le \|D(\theta_{\rm left})\|
                         +\int_{K_0}\|D'(\theta)\|\,d\theta .
        \quad}                                                      \tag{6}
$$
写成左端常数和导数积分，每个导数右侧只乘部分和 $\sum_{\theta_i\ge\theta} S[K_i]$。这是正交投影，因固定端点无原子。于是由稠密性得到 (4)。撤去共同平移时，对这份和的平方范数逐项配对，用通道稿 (1) 中 $\mathcal T_I$ 的平移协变及 $S[K_i]$ 约化平移，只是对同一固定 $v$ 反向平移。这里用的是[通道稿 (1)](channel.md)，无需假设 $\pi$ 本身的正能量。

## 回到给定的转移

取 $\widehat\rho\in C_c^\infty((-\infty,0))$，在所有 $q\cdot n_\theta$ 的所需紧集上为一。故 $h=\rho*_{n_\theta}h$ 对 $\theta\in K_0$ 同时成立，其中卷积为
$$
            (\rho*_{n_\theta}h)(x)=\int \rho(v) h(x-v n_\theta)\,dv .
$$
取光滑紧支 $h_m\to h$ 在 Schwartz 拓扑成立，令 $B=\int h_m(x)\tau_x(A)\,d^3x$，它有界紧局域。对应的 $B_\theta$ 在算子范数连续可微，且
$$
      \sup_{\theta\in K_0}
        \big(\|B_\theta-L\|+\|\partial_\theta B_\theta\|\big)
              \le C_\rho\|A\|\,\|h_m-h\|_{W^{1,1}}\to0 .
$$
只需对卷积作导数，因 $\int |v\rho(v)|\,dv<\infty$。在上述求和中以 $L$ 替换 $B_\theta$，由 (6) 只付一次此误差。先对每个固定 $m$ 送 $R\to\infty$，再送 $m\to\infty$，得 $\pi(L)V S[K_0]=0$。用[通道稿 (2)](channel.md)即得 (1)。

**范围。** 若 $\widehat h$ 在整个开过去类时锥内且有紧支，可直接取 $K_0=I$。对类空转移必须保留角条件。本页不排除与方向平行的零转移，也没有从单方向的零向不降推出一般 Stinespring 表示的独立正能量。
