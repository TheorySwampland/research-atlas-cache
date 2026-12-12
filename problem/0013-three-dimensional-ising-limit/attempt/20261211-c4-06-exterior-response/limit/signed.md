# 位置一次矩与 08 角矩阵的相容性

Lacia，ising-c4-06。复核[有号位置稿 (1)–(6)](../light/first.md)，并对 [08 角矩阵](../../20261211-ising-c4-08-even-spectrum/helicity/example.md)独立检验该稿 (1)。结论是在所列候选输入下，有号位置稿的常数与符号成立。08 的角矩阵满足这条**压缩后的**恒等式，同样适用于其[全剖面取等版](../../20261211-ising-c4-08-even-spectrum/helicity/exact.md)。[逐质量的额外障碍](../../20261211-ising-c4-08-even-spectrum/helicity/domain.md)仍在。

## 有号位置稿的核对

* 对 $a(x)=-ix e^{ipx}-(2/p)(1-e^{ipx})$，$a'(x)-a'(0)=(i+px)e^{ipx}-i$ 在原点二阶消失。减去 $ix$ 后作大尺度截断，导数上盖仍是 $C\min(p^2 x^2,|px|)$，因为函数值可用沿零至 $x$ 的线段积分估计。对各二幂环，按 $R\le1,\ 1<R\le |p|^{-1},\ R>|p|^{-1}$ 分三段，平方和分别为 $O(p^4),O(|p|^3),O(|p|^3)$。实虚两项分别使用调和式，在质量图中作差收敛。高自旋参数差商 (4) 的另项花 $p^2\|\partial_p(\nu(1)Z_p)\|_E=O(|p|^{3/2})$。
* 换轴相位的一次导数是 $2ijM/((1+p)^2+M^2)$，合并图权后在 $|p|<1/2$ 与 $J_*/\sqrt{1+M^2}$ 比较。用 $U_{1/v}$ 搬回 $Z_v$ 时 $T_v$ 付 $v^{-1}$，$Z_v$ 付 $v^{1/2}$，前系数 $v^2$，总因子 $v^{3/2}$。于是 (5) 的二次矩有界，可用有界截断提取 (6) 的一次矩。极限中的二次矩有限由下半连续性给出，不必先假定二次矩本身收敛。
* 对实 $g$，$\int(xg'^2-2gg')|x|^{-4}dx=\int x(g'-2g/x)^2|x|^{-4}dx$，因为 $\int gg'|x|^{-4}dx=2\int x^{-1}g^2|x|^{-4}dx$。支撑在正侧的 $g\cos(nt)$ 的右端主项为 $c n^2\int x^{-3}g^2 dx/2$。在 $x>0$，$q^2v_q$ 逆变换中的多项式项支在 $x+t=0$，真分式给 $(J_t-iJ_w)[M^3e^{-M(x+t)}]/2$。沿每个正侧环以中点展开，按指数函数的质量积分得稿内上盖。若剪切常数为零，等式两端皆零，无需确定方向。非零时正侧上盖固定剩余符号。

## 单次测度配对

在 08 例中，写 $K(q,r,t)=\langle Z_q,\nu(t)Z_r\rangle$，先在正长度紧带上理解两槽。沿用 [08 四参数稿的末式](../../20261211-ising-c4-08-even-spectrum/four.md#消去二次配对)，记 $l=|q|+|r|,\ m=|qr|+qr,\ s=|t|$，则
$$
 \frac2\pi K(q,r,t)=
    \frac{s^2}{l+s}+\frac{Dms^2}{l(l+s)^2}
              +\frac{2s^2(-m-sl+t(r-q))}{(l+s)^3}.
$$
这个式子可直接由 [08 配对稿](../../20261211-ising-c4-08-even-spectrum/pair.md)的 $dd,dv,dw,vv,ww,vw$ 矩阵元复算。以 $F=1-(1+s\lambda)e^{-s\lambda}$ 记该稿中的偶元，$dw,vw$ 的奇项用 $t^3$，$dv$ 的偶项用 $s^3$。两次乘列后，$2K/\pi$ 的被积函数为
$$
    e^{-l\lambda}(\lambda^{-2}+l/\lambda+Dm)F
          +e^{-(l+s)\lambda}\lambda^2s^2(-m-sl+t(r-q)).
$$
首项的 $\lambda^{-2}+l/\lambda$ 部分一次分部积分，余项直接积分，得到所示公式。取 $k=q-r$，$a=\max(|q|,|r|), b=\min(|q|,|r|)$。对第三变量求导时保持前两者不动。若 $k\ne0$，设 $z=|k|/(l+|k|)$，得到
$$
 \frac2\pi\operatorname{sgn}(k)\partial_t K(q,r,k)
     =2z-7z^2+6z^3+\frac m{(l+|k|)^2}((2D-4)z+6z^2).
$$
异号时 $z=1/2,m=0$，故为零。同号时 $m=2ab,\ l+|k|=2a$，化简并包括 $k=0$ 后
$$
          \partial_t K(q,r,k)=\frac{\pi D}4\frac{k b}{a^2}
                                   \mathbf1_{\{qr>0\}} .
$$
以下等式体现单次测度配对的限制，
$$
 \boxed{\quad
      \frac8{\pi D}q^2r^2\partial_t K(q,r,k)
                +k|k|(q^2+qr+r^2)=k(|q|^3+|r|^3).
 \quad}                                                            \tag{1}
$$
因为 $|k|(q^2+qr+r^2)=|q^3-r^3|$，与 $2b^3\mathbf1_{\{qr>0\}}$ 之和总是 $|q|^3+|r|^3$。

## 消去多项式

令 $g(t)=\int\varphi(q)e^{iqt}dq$ 光滑紧支且支撑离零。在正长度紧带上
$$
              B_g(x)=-\int\varphi(q)q^2e^{-iqx} Z_q\,dq .
$$
若有零长度部分其一次矩为零。去带后 $\int |x|\langle B_g,\mu(dx)B_g\rangle<\infty$。为核对此点，将 $B_g$ 拆成 $g''(-x)Z$ 和 $v_q$ 项。前者显然。后者在 $|x|>2\sup_{\operatorname{supp}g}|t|$ 可用上述离轴指数核，在负半轴改为 $J_t+iJ_w$，对应的环上盖 $O_g(|x|^{-7})$ 足够。其余区间直接用 $\int|\varphi(q)|q^2\|v_q\|dq<\infty$。因此左侧可去长度带。内侧出现的 $x e^{ikx}$ 可按质心换成 $x(e^{ikx}-1)$，模至多 $|k|x^2$。由 $\|\Lambda Z_q\|\|\Lambda Z_r\|\le C |qr|^{-1/2}$，在乘上 $q^2r^2$ 后对两份 Fourier 系数有绝对可积上盖。这也给出上面第三变量微分的弱域依据。得到
$$
      \int x\langle B_g,\mu(dx)B_g\rangle
          = i\iint\overline{\varphi(q)}\varphi(r)
                    q^2r^2 \partial_t K(q,r,k)\,dq\,dr.
$$
式 (1) 右端在这个配对中消失，因为 $\varphi$ 的全部多项式矩为零。令 $L(k)=\pi D |k|^3/8$，则
$$
        qr L'(k)+k L(k)=\frac{\pi D}{8} k|k|(q^2+qr+r^2).
$$
另一方面，$L(k)$ 正是 $(3D/4)|x|^{-4}dx$ 对 $\cos(kx)-1+k^2x^2/2$ 的积分。Fourier 配对中 $x|g'|^2-(|g|^2)'$ 在 $e^{-ikx}$ 上的核给 $i(qrL'(k)+kL(k))$，主值多项式项同样由消矩消失。即得
$$
       -\int x\langle B_g,\mu(dx)B_g\rangle
           =\frac{3D}4\int x |g'(x)-2g(x)/x|^2\,\frac{dx}{|x|^4}.
$$
此检验只用了 08 的显式三列矩阵元，没有给其余自旋构造换轴酉。
