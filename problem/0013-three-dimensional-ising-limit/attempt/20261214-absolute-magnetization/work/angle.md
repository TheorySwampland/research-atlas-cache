# 固定幂指数以后，导数误差在对数口径上可积

沿用[口径表 (1)–(10)](aperture.md)及其全部前件。这里改表，使 $p,\gamma$ 只选一次。令 $D>0$ 足够小，仍以 $D$ 表角度上端，盘则写 $D_r$。定义
$$
 \begin{aligned}
   \sigma&=D z,& \Lambda&=D^3 z^3 w,&
   \tau&=D^9\Lambda/100,& u&=D^{12} z^2\Lambda q .
 \end{aligned}                                                       \tag{1}
$$
$z,w,q$ 的密度同[原表](aperture.md)，$p$ 足够小，$0<\gamma<p/20$。$\Lambda$ 是要保留斜率的直长比，$L=100\tau=D^9\Lambda$ 才是[补齐图](shoulder.md)用的上盖直长比，$l=ur$ 为真实直长。取 $D$ 足够小，都是该图的允许参数。以下固定取 $D_*<1$，可随 $p,\gamma$ 一次性减小，令 $0<D\le D_*$。

## 结果

在原表的 $H,J,S,P$ 上各加下标 $D$，一律用 (1) 定义，特别
$$
        S_D=\left\langle\int_\sigma^{\pi/2}
                                  Z_\Lambda(t,\theta)\,d\theta\right\rangle .
$$
$k$ 为原表双边平滑正核，$K_D=k*H_D$，卷积只对时间。则在所引候选前件下，
$$
 \boxed{\begin{split}
     \partial_t K_D\ \ge\ &
          \pi k*(J_D-x)+\tfrac{\pi}{2} k*S_D+2\pi k*P_D
                             -C D^{1/2}(1+k*J_D),\\
    \left|\partial_{\log D} K_D-30\pi k*P_D\right|
                     &\le C D^3(1+k*J_D) .
 \end{split}}                                                       \tag{2}
$$
常数可依赖固定指数及核。特别可令 $D$ 随时间变，$|(\log D)'|\le 1/30$ 时仍可在第一式中保留 $\pi k*P_D$。还可用 (2) 第一行将一份小的 $k*P_D$ 移到左边写成沿 $D$ 变小的方向导数。不同于逐次选取新幂指数，固定表中 $u$ 的每个分位都正比于 $D^{15}$。

## 先把角误差中的大外翼拿开

[两翼 (3)](wing.md)在[补齐 (4)](shoulder.md)的应用中，右边 $W_\sigma$ 可换成
$$
  W_\sigma^\circ=1+F_r(Cr)
        +\int_{c\sigma}^{\pi/2}\frac{Z_L(t,\phi)}{\phi}\,d\phi
        +\int_{c_0}^{\pi/2} Z_C(t,\phi)\,d\phi                       \tag{3}
$$
后乘常数，$c_0>0$ 固定。这里按时间测试可以扩大一次 $I^+$。给出这个改动的依据。四熵式的负部只用两只各自从原盘伸出的单侧读数。在原向看左翼，把原直长 $u$ 加上小斜率部分一起扩成 $L$，余下的大凸起与新的左盘顶点有固定角隙。故用[两翼稿最后一段](wing.md)的第二次四熵式即可。此处只给第一式中实际量到的根角取值，只要在对方半圆，真圆这一整段都是第二次的 $J_P$。单根速度至少 $r$。第二次四熵式取固定的最小角，费用由 (3) 的第一、二、四项上盖。

朝相反方向看右翼，主角用新上方 $n_{\sigma/2}$。$\theta\ge\sigma$ 时新角 $\theta-\sigma/2\ge\theta/2$，小斜率那片的水平超长至多 $6\tau r\theta/\sin\theta$，仍小于 $Lr$。附加圆的径厚至多 $0.023r\theta^2$，只在 $\theta\ge1/5$ 处出现。新上方和新盘心使其角度改变至多 $\sigma/2+O(L)$，还有固定余量，径厚仍小于新角平方乘 $r/8$。故同样可再用一次固定角隙的四熵式。接近底部、用 $n_{-1/4}$ 作上方的部分直接用 (3) 末项。对直边比较中另一只参考盘的使用同理。这些补充均是在有根比较完成后按 $t$ 积分，固定其余无量纲参数，故不对第二次的误差再求导。

## 两组角的吸收

仍用原表的 $\mu_2$，但密度变为 (1)。$\partial_{\log\sigma}$ 在固定 $\Lambda,u$ 时对应旧稿的同一向量场，此处将 $D$ 当固定数。实际作用在[补齐 (6)](shoulder.md)的是固定 $\tau,u$ 的偏导，两者相同。因而原表 (4) 仍成立。令
$$
      T_D=\int d\mu_2\int_0^{\pi/2}
        \left[\frac{\sigma}{\theta}{\bf1}_{\theta\ge c\sigma}
             +\frac{\theta}{\sigma}{\bf1}_{\theta\le\sigma}\right]
                                              Z_L(t,\theta)\,d\theta .
$$
主张有绝对几何常数 $C_1$，使
$$
                   T_D\le C_1 p S_D+C_1 D^{1/2}(S_D+J_D).          \tag{4}
$$
以下证明分开 $z$ 的幂密度和 $w$ 的幂密度，常数对两个小指数都一致。

按 $2^m\sigma\le\theta<2^{m+1}\sigma$ 分档，核在该档至多 $C_c 2^{-|m|}$。取 $j$ 为正整数，令 $z'=2^{-j}z,\ w'=w/2$。按 (4) 所用的绝对密度上盖，换元后的分布由 $C2^{jp}$ 倍原概率表的 $z',w'$ 边际上盖。因为两新参数都小于一半，原密度中的高端截断在此为一，$2^\gamma$ 有共同上界。令 $\sigma'=D z'$，$\Lambda'=D^3(z')^3 w'$。

先取 $2^m\ge D$ 的档。用
$$
    j=\max(1,1-m),\,\dots,\,
            \max(1,1-m)+\lfloor 1/p\rfloor .
$$
每一选择都使 $\theta\ge\sigma'$。$D_*$ 取到充分小以后，$2^{-3j-1}\ge D^9$，故 $\Lambda'\ge L$。于是这一档的 $Z_L$ 积分由新表的 $Z_{\Lambda'}$ 同档上盖。对同一个 $m$ 把各个 $j$ 得到的上盖取算术平均。在新变量中所积角段为 $[2^{m+j}\sigma',2^{m+j+1}\sigma')$，随 $j$ 互不重叠，全被 $[\sigma',\pi/2]$ 收入。故该档费用至多
$$
              C p\,2^{-|m|}\max(1,2^{-mp}) S_D .
$$
这里 $2^{p\lfloor1/p\rfloor}\le2$。这些系数可和。

其余 $2^m<D$ 的档只用 $j=1-m$。不管 $\Lambda'$、$L$ 的大小，在当前角档上总有
$$
         \int_{\rm 档} Z_L\le
                  \int_{\sigma'}^{\pi/2} Z_{\Lambda'}+j_{\Lambda'} .
$$
这是因为 (1) 中的 $Z$ 按长度非降，放至更长后增加的完整质量不超过 $j_{\Lambda'}$。因而总费用至多 $C\sum_{2^m<D}2^{m(1-p)}(S_D+J_D)$。这就证明 (4)。

## 从偏导数到沿时间的导数

(1) 给 $u/(\sigma\tau)=100D\sigma$。在[补齐 (6)–(8)](shoulder.md)中以 $L$ 代替该页的 $\Lambda$，并用 (3)。主损失可以从 $\int_0^\sigma Z_L$ 放宽到 $\int_0^\sigma Z_\Lambda$，于是仍保留 $\pi(J_D+S_D-x)$。误差中有 (4) 的第一项，以及 $\sigma$ 乘大的固定角读数。后者用
$$
          \int_{c_0}^{\pi/2} Z_C
                   \le\int_\sigma^{\pi/2} Z_\Lambda+j_\Lambda .
$$
在 $\mu_2$ 下积分时，可先令 $z'=z/2,\ w'=w/2$，用
$\int_{c_0}^{\pi/2} Z_C\le\int_{\sigma'}^{\pi/2} Z_{\Lambda'}+j_{\Lambda'}$
再换元。$D_*<c_0$。$F_r(Cr)$ 用[原表 (5)](aperture.md)，那里控制 $F$ 只用 $\Lambda$ 的边际。故其余误差只付 $C D(1+J_D+S_D)$ 的时间积分。

长度项不需 $j_u$ 的积分有相同上盖。确实
$$
                u j_u\le F_r(ur)\le F_r(Cr),\qquad u\le D^{15}.
$$
按[原表 (6)](aperture.md)两次分部即可得 $C D^{15}(1+J_D)$ 的费用。又
$$
        \partial_{\log D} H_D
                   =30\pi\langle P_0+l^2 f_{rl}/8\rangle ,
$$
直接由 $l=rD^{15}z^5 w q$。先用正参数内的光滑表，再下截去零，分部时导数只付相同的密度上盖。取光滑卷积后可逐个 $(D,t)$ 读出两式。也可先用分布导数，$K_D$ 对 $\log D$ 的光滑性由 $q$ 的密度平移和半盘的对数多项式上盖得到。按原表 (10) 以后相同的分割使各项卷积。先令 $p$ 小到吸收 $C_1 p$ 倍的 $k*S_D$，再固定 $\gamma$、减小 $D_*$。得到 (2)。

下面记录两条后用推论。对任何固定的单位段非负光滑测试，可在第一式中保留 $\pi S_D$，代价为
$$
   C\|\psi\|_{C^2}\int_{I^+}
           \{p S_D+D^{1/2}(1+S_D+J_D)\}\,dt .                     \tag{5}
$$
不需要 $p$ 变小的序列，因为取等时 $k*S_D\to0$。其次，[原表 (11)–(13)](aperture.md)中关于 $J_D,S_D,P_D,F_r(D^3 r)$、$H_D$ 的结论仍成立，用 (5) 付局部误差即可。这里**不沿用**原表在 (12) 后对 $j_u$ 的附加结论，因 $u/\Lambda$ 含有变小的 $D^{12}$。直接对 $F_r(D^3 r)$ 用 $D^3/\gamma$ 乘 $J_D$ 的上盖即可。
