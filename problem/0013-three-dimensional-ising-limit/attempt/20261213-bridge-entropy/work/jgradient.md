# 把三球总和式改成局部下降式

采用[三角形总和式 (1)–(7)](jrtriangle.md)、[去曲率三球量 (1)–(3)](jrdiss.md)及所引候选输入。仍假定**实际非固定切线 $X=X_v$ 有固定的短端，最高作用能量 $h<2$**。不要求长端存在，不要求边际慢变，不预设三迹的符号。

## 1　结果

时间 $t=\log s$。以下在对数变量中写 $E(t)=E_X(e^t)$，其它量同理。记
$$
          a=\frac{\pi^2 V}{6},\qquad c=\frac29,\qquad
          P(t)=\int_{-\infty}^t e^{-\lambda(t-u)}E(u)\,du ,
          \qquad \lambda=2\gamma
$$
取[三角形稿 (2)](jrtriangle.md)合用的 $\gamma$。有一份在当前对数尺度两旁以指数尾收敛的修正 $D_0(t)$，使
$$
       \boxed{\qquad
            (G+D_0)'(t)=-aE(t)-c\mathcal T(t).
                \qquad}                                          \tag{1}
$$
再取
$$
             \Phi(t)=G(t)+D_0(t)+aP(t)/2 .
$$
有仅依当前轨道所用上盖的 $\varepsilon>0$，使几乎处处
$$
    \boxed{\qquad
      P(t)\le\varepsilon \ \Longrightarrow\
          \Phi'(t)\le -a E(t)/2-a\lambda P(t)/4 .
             \qquad}                                             \tag{2}
$$
量均取局部绝对连续版本。特别，存在 $\eta_X>0$，所有 $E(t)<\eta_X$ 的区间上均有 (2)，包括任意快的趋近与任意多次进出。不必有[原压差定号稿 (2)](jrsign.md)的历史能量比较。代价是改用修正量。**若长端为任意固定律，$\Phi$ 必最终严格下降，且与原去曲率压差同终值。** 短端亦严格下降且初值零。$G$ 的终值仍未证明是固定律的函数。

## 2　显式修正与方向

由 $J'=3J-N$ 得 $(G-J/3)'=N/3$。置
$$
      k(u)=K(e^u),\qquad
      A(t)=\int_\mathbb R k(u)\!\int_0^u E(t+v)\,dv\,du .
$$
内积分为有向积分。由 $k(u)\le C e^{-|u|}$ 及其积分为 $\pi/4$ 得
$$
       A'(t)=\int k(u)E(t+u)\,du-(\pi/4)E(t).
$$
这是二点项的修正。为处理三点项，按[三角形稿 (5)](jrtriangle.md)，对 $0<d\le1$ 用 $\chi=1$、$z$ 的积分区间为 $[0,d]\cap[\sqrt a,1]$，取该稿的对称权，记作 $L_d$，三边变量此处沿用该稿而与常数 $a$ 无关。写
$$
        T(u,d)=\int L_d\, d C_{e^u}^{(3)},\qquad
        B(t)=\int_t^\infty T(u,e^{t-u})\,du .
$$
此处 $B$ 是校正项，与三球二次量 $B_v$ 有别。特别 $T(u,1)=\mathcal T(u)$。据该稿 (6)–(7) 后的截尾估计，
$$
              |T(u,d)|\le C d\,P(u)^{3/2},                         \tag{3}
$$
故 $B$ 有界。若 $R(t)=N(t)+2\pi V\int k(u)E(t+u)\,du$，把该稿 (5) 中的区间积分表示为两个下端截尾之差，精确得到
$$
       \int_p^q R(t)\,dt=
         -\frac23\left[\int_p^q\mathcal T(t)\,dt+B(q)-B(p)\right].
$$
确实在 $p\le u\le q$，上限已满，下限径比为 $e^{p-u}$。在 $u>q$ 两限都未满，恰给上述差。这个恒等式同时证明 $B$ 局部绝对连续。于是
$$
              D_0=-J/3+(2\pi V/3)A+(2/9)B
$$
给 (1)。各项尾部由 (3)、$k$ 的上盖和[邻近尺度控制 (1)](jrdiss.md)控制。具体为某 $\nu>0$ 有
$$
             |D_0(t)|+P(t)\le C_X\int e^{-\nu|u|}E(t+u)\,du .      \tag{4}
$$
这里用 $P$ 有界把 $P^{3/2}$ 换成 $C P$，指数卷积后取较小的指数。

最后由 $P'=E-\lambda P$ 和 $|\mathcal T|\le C P^{3/2}$，
$$
         \Phi'\le -aE/2-a\lambda P/2+c C P^{3/2}.
$$
取 $cC\sqrt\varepsilon\le a\lambda/4$ 即证 (2)。若 $E(t_i)\to0$，实际切线紧性和零集恰为固定集给 $E(t_i+u)\to0$ 对每个固定 $u$，故 (4) 右端趋零。这就给出 $\eta_X$ 的选择及所有固定端的端值说法。注意只有 $D_0$ 和 $P$ 在这里有共同的有界性，未由此得到 $G$ 在整条轴上的有界性。

## 3　任意区间上的强制代价

不使用未知的三迹符号，由同一计算，对任何 $p<q$，
$$
 \Phi(q)-\Phi(p)+\frac a2\int_p^q E\,dt+\frac{a\lambda}4\int_p^q P\,dt
              \le c\int_{\{p<t<q:\ P(t)>\varepsilon\}}
                                   (-\mathcal T(t))_+\,dt .         \tag{5}
$$
因此如果两端固定且修正压差最终回到非负值，必须在离开小迹区的那一段产生足额的**负**三迹。由于 $P$ 两端都为零，$\int\lambda P=\int E$，右边至少为 $3a\int E/4$。这将可能破坏下降的部分限制到了离开固定集的区间。若要应用于整个原题，首先须处理无此短端的实际轨道，即使在此分支中还须控制 (5) 右边及端值。单靠压差的严格局部下降并不能排除往返。
