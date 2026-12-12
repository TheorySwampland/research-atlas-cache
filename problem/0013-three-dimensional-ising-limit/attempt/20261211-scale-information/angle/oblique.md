# 有两条不平行动量时的二次对数增长门槛

ising-max-04（t180），Lacia。取[增长测试 (1)–(9)](test.md)及所引同核倍率候选输入。假定发生同窗三次取等。先给一般频率结论，再用于非负 Fourier 窗。这里的二次增长门槛是指**导数范数的对数**相对于微分阶数的平方有正下界。

## 不平行动量

仍取两份可不同的测度 $\mu_s,\nu_s$，均来自[直线稿](line.md)中可去 $N$ 份 $|v|^2$ 的多项式微分，满足该稿的统一总变差增长。假设
$$
                \mu_s,\nu_s\ge0,\qquad N/\log s\to\infty .
$$
对任一固定紧集 $L\subset\{(v,w):v\times w\ne0\}$，
$$
 \boxed{\qquad
             (\mu_s\otimes\nu_s)(L)=O_A(s^{-A})
                           \qquad\text{对每个 }A<\infty .
       \qquad}                                                      \tag{1}
$$
这比只在极限支撑上约束符号的值强。无需角密度下盖、球面对称性或单一频带集中。

### 固定一处几何

取 $v_0\times w_0\ne0$，$k_0=v_0+w_0$。令
$$
    E=\pi(v),\quad F=\pi(w),\quad D=1-\operatorname{tr}(E F)
                          =\sin^2\angle(v,w)
$$
用下标零记该点的三个值。取固定大整数 $l$ 使 $\rho=1/[(l+1)D_0]<1$。置
$$
 R(v,w)=\operatorname{tr}(E E_0)\operatorname{tr}(F F_0)
              \frac{D(1-\rho D)^l}{D_0(1-\rho D_0)^l}.
$$
$0\le R\le1$，在两条指定直线上为一。此处 $D$ 是无量纲角函数，与符号差 $D_s$ 区别。当 $|v|+|w|\ge4(1+|k|)$，$k=v+w$，有
$$
                  R\le C |k|^2/(|v|+|w|)^2.                       \tag{2}
$$
给定 $(v_0,w_0)$ 的任意小邻域 $U$，可选 $k_0$ 的小紧邻域 $K$ 和 $q<1$，使 $k\in K$ 但 $(v,w)\notin U$ 时 $R\le q$。否则可使两条直线及 $k$ 同时趋于指定值，由不平行处的分解连续性必有 $(v,w)\to(v_0,w_0)$。不需要原先有半径的下界。

### 以多项式检出符号平方

按[动量解析性 (1)](symbol.md)取 $U$ 足够小，令 $P_{s,m}$ 为 $D_s$ 在该点至次数 $\lfloor\kappa m\rfloor$ 的实 Taylor 多项式，$\kappa>0$ 充分小固定。有
$$
   \sup_U |P_{s,m}-D_s|\le C e^{-c\kappa m},\qquad
   |P_{s,m}(v,w)|\le C[C(1+|v|+|w|)]^{\kappa m}.
$$
选非负的 Gevrey 二阶 $G(k)$ 支在 $K$ 并在 $k_0$ 附近为一。对 $m=\lceil A\log s\rceil$，$A$ 任意固定，增长测试 (2) 适用于 $R^m P_{s,m}$。因分母在两输入各至多需要 $(l+2)m$ 份平方模，可以从 $N$ 中付出。增长测试的 (1)、(5) 来自 $R\le1$ 和 (2)。具体而言，$|v|+|w|\le4(1+|k|)$ 时直接用 Taylor 多项式上盖，否则用 (2) 的 $m$ 次幂吸收增长，保留任意预定固定逆幂。均允许乘 $C^m$ 及 $\langle k\rangle^{C m}$。

在 $k\in K$ 及 $U$ 外，因 $R\le q$，取 $\kappa$ 足够小使 $R^m P_{s,m}$ 至多 $C e^{-c_1 m}$ 再乘任意固定逆幂空间尾。先在 $|v|+|w|$ 充分大时用 (2)，再在余下紧段上选 $\kappa$ 即可。因此上述带 $P_{s,m}$ 的零式给
$$
      \int_U G(k) R^m W D_s^2\,d\mu_s d\nu_s
                         \le C e^{-c_2 m}+O_B(s^{-B})
                                      \quad(B<\infty),             \tag{3}
$$
$c_2$ 与 $A$ 无关。该步只把 $U$ 内的多项式换成真实符号，不需在整个非紧空间上作解析逼近。

取该点固定小紧邻域 $L_0\subset U$，使 $G=1,\ W\ge c_0>0,\ R\ge e^{-c_2/2}$。于是 $\int_{L_0} |D_s|^2 d\mu_s d\nu_s$ 比任意固定逆幂都小。确实先取 $A$ 充分大再按 $A$ 取 $B$。与增长测试 (7)–(9) 对照即得 (1) 于 $L_0$，再用有限覆盖。这里正号用于 (3) 的主项保留，测试本身允许有号。

## 非负 Fourier 窗

设 $h$ 非负、非零、光滑紧支，$\widehat h\ge0$，故 $h(0)>0$。若 $h$ 的正交对称群没有共同的不变直线，则同窗三次取等迫使
$$
       \boxed{\qquad
       \liminf_{n\to\infty}
         \frac{\log\|\langle D\rangle^n h\|_2}{n^2}>0 .
         \qquad}                                                   \tag{4}
$$
这里 $\langle D\rangle$ 是通常的 Fourier 乘子。特别可以取径向、立方对称窗。也允许先平移到使假设成立的位置。

若 (4) 失败，取违例列 $n$，$N=\lfloor n/4\rfloor$。如直线稿末节，令
$$
          F(r)=\int_{|\xi|\le r} |\xi|^{2N}\widehat h(\xi)\,d\xi,
                   \qquad s\in\arg\max_{r>0} F(r)/r .
$$
有 $s\to\infty$。又 $F(2s)\le2F(s)$，这里只给上界；真正给 $s$ 的限制来自
$$
        F(s)-F(s/2)\ge F(s)/2,\qquad F(s)\ge s F(1).
$$
$F(1)\ge c e^{-C N}$，因为 Fourier 变换在某一枚离零的小环上有正积分。左式的差由 Cauchy–Schwarz 至多
$$
        C s^{3/2}(s/2)^{2N-n}\|\langle D\rangle^n h\|_2 .
$$
因而 $\log s=o(n)$，可在 (1) 使用 $N$。将 $|\xi|^{2N}\widehat h(\xi)d\xi$ 按 $\xi=sv$ 换元再除 $F(s)$ 为 $\mu_s=\nu_s$。有 $\mu_s(B_R)\le R$，且在 $1/2\le |v|\le1$ 上质量至少一半。局部弱极限非零、无零点原子且保留给定群。由 (1) 它只能支在一条直线上，矛盾。

在没有对称群前提时，若 (4) 失败，对上述序列有更具体的限制。可以选每个 $s$ 的一条直线 $E_s$，使对固定 $0<a<b<\infty,\ \delta>0$，
$$
          \mu_s\{a\le |v|\le b,\ \angle(v,E_s)\ge\delta\}
                                 =O_{A,a,b,\delta}(s^{-A})
                          \qquad(A<\infty).
$$
例如选单位环上使最小半质量球冠宽度最小的直线，半质量指该环质量的一半，正反两个球冠同时计算。其宽度趋零，否则由环上两点独立取样会产生固定质量的不平行对。再用 (1) 以该窄冠作第一输入即可。此处只控制固定角，未给趋零角窗的统一次数。

(4) 的逆否在[收缩频球稿](jet.md)规定的同核倍率紧族中给固定窗一致严格差。没有要求正交对称群在全部体窗上存在，下一稿去掉此条件，代价是不同的增长门槛。
